#!/usr/bin/env python3
"""agents-md 行为用例 runner。

用法：
  python3 evals/run.py --dry-run                    # 只校验用例结构与断言，不调模型
  python3 evals/run.py --cmd 'claude -p {prompt}'   # 真跑：每条用例建临时工作区执行并核对产出
  python3 evals/run.py --cmd '...' --case audit-read-only --keep

仅标准库；不联网；不改动仓库文件（--keep 时写入 evals/.runs/）。
"""
import argparse
import hashlib
import json
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWN_CHECK_KEYS = {"file", "must_contain", "must_not_contain", "unchanged", "stdout_contains"}


def load_cases():
    data = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))
    return data.get("evals", [])


def validate(cases):
    fails = []
    seen = set()
    for i, case in enumerate(cases, 1):
        for field in ("id", "name", "prompt", "checks"):
            if not case.get(field):
                fails.append(f"case {i} 缺字段 {field}")
        if case.get("name") in seen:
            fails.append(f"case 名称重复: {case.get('name')}")
        seen.add(case.get("name"))
        checks = case.get("checks") or {}
        unknown = set(checks) - KNOWN_CHECK_KEYS
        if unknown:
            fails.append(f"case {case.get('name')} 未知断言键: {sorted(unknown)}")
        if not ({"file", "unchanged", "stdout_contains"} & set(checks)):
            fails.append(f"case {case.get('name')} 没有任何可判定的断言")
        if not isinstance(case.get("files", {}), dict):
            fails.append(f"case {case.get('name')} 的 files 必须是 path->content 映射")
    return fails


def snapshot(workspace: Path) -> dict:
    state = {}
    for path in sorted(workspace.rglob("*")):
        if path.is_file():
            state[str(path.relative_to(workspace))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return state


def materialize(workspace: Path, files: dict):
    for rel, content in files.items():
        target = workspace / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")


def evaluate(case, workspace: Path, before: dict, output: str):
    results = []
    checks = case["checks"]
    if checks.get("unchanged"):
        after = snapshot(workspace)
        results.append(("unchanged: 工作区未被改动", before == after))
    target = checks.get("file")
    if target:
        path = workspace / target
        if not path.exists():
            results.append((f"{target} 已生成", False))
        else:
            text = path.read_text(encoding="utf-8", errors="replace")
            for needle in checks.get("must_contain", []):
                results.append((f"{target} 含「{needle}」", needle in text))
            for needle in checks.get("must_not_contain", []):
                results.append((f"{target} 不含「{needle}」", needle not in text))
    for needle in checks.get("stdout_contains", []):
        results.append((f"输出含「{needle}」", needle in output))
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="只校验用例结构")
    parser.add_argument("--cmd", help="agent 命令模板，{prompt} 会被替换")
    parser.add_argument("--case", help="只跑指定 case name")
    parser.add_argument("--keep", action="store_true", help="保留工作区到 evals/.runs/")
    parser.add_argument("--timeout", type=int, default=900)
    args = parser.parse_args()

    cases = load_cases()
    problems = validate(cases)
    if problems:
        for p in problems:
            print(f"FAIL  {p}")
        sys.exit(1)
    print(f"用例结构 OK（{len(cases)} 条）")
    if args.dry_run or not args.cmd:
        for case in cases:
            print(f"  - {case['name']}: {case['prompt'][:60]}…")
        if not args.cmd:
            print("未提供 --cmd，仅做结构校验。真跑示例：--cmd 'claude -p {prompt}'")
        return

    if args.case:
        cases = [c for c in cases if c["name"] == args.case]
        if not cases:
            print(f"FAIL  未找到 case {args.case}")
            sys.exit(1)

    argv = shlex.split(args.cmd)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    failures = 0
    for case in cases:
        workspace = Path(tempfile.mkdtemp(prefix=f"agents-md-{case['name']}-"))
        materialize(workspace, case.get("files", {}))
        before = snapshot(workspace)
        substituted = [a.replace("{prompt}", case["prompt"]) for a in argv]
        print(f"\n=== {case['name']}")
        try:
            proc = subprocess.run(substituted, cwd=workspace, capture_output=True,
                                  text=True, timeout=args.timeout)
            output = (proc.stdout or "") + (proc.stderr or "")
            print(f"    exit={proc.returncode}, output={len(output)} chars")
        except (subprocess.TimeoutExpired, FileNotFoundError) as exc:
            print(f"    FAIL  执行失败: {exc}")
            failures += 1
            shutil.rmtree(workspace, ignore_errors=True)
            continue
        for label, ok in evaluate(case, workspace, before, output):
            print(("    PASS  " if ok else "    FAIL  ") + label)
            failures += 0 if ok else 1
        if args.keep:
            dest = ROOT / "evals/.runs" / stamp / case["name"]
            dest.mkdir(parents=True, exist_ok=True)
            shutil.copytree(workspace, dest / "workspace")
            (dest / "output.log").write_text(output, encoding="utf-8")
            print(f"    保留: {dest}")
        shutil.rmtree(workspace, ignore_errors=True)

    print(f"\n{failures} failed" if failures else "\nall cases passed")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
