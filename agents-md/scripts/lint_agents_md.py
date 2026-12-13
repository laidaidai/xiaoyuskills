#!/usr/bin/env python3
"""AGENTS.md 产物检查。

用法：
  python3 scripts/lint_agents_md.py AGENTS.md
  python3 scripts/lint_agents_md.py <项目目录> [--max-rules 25] [--max-lines 60] [--strict]

FAIL 项必须修完再交付；WARN 项按判断处理，--strict 时 WARN 也计为失败。
仅标准库；只读文件，不改写。
"""
import argparse
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = ("项目入口", "工作原则", "安全边界", "验证与维护")
EMPTY_FILLERS = re.compile(r"^\s*[-*|]?\s*(无|无。|None|N\/A|TBD|TODO|待补|待定|待填写|待补全)\s*\|?\s*$", re.I)
VALUE_STRONG = ("高质量", "极致", "优雅", "美观", "丝滑", "体验优先")
VALUE_WEAK = ("尽量", "重视", "保持简洁", "专业")
LEGACY_PHRASES = ("靠视觉层级与间距自解释", "禁堆次要标签", "禁堆教学段落", "6 条要点", "6-bullet")


def lint(path: Path, max_rules: int, max_lines: int):
    fails, warns = [], []
    lines = path.read_text(encoding="utf-8").splitlines()
    text = "\n".join(lines)

    for i, line in enumerate(lines, 1):
        if EMPTY_FILLERS.match(line):
            fails.append(f"L{i}: 空占位行 {line.strip()!r} —— 直接删掉该行或字段")

    headings = [(i, l.strip()) for i, l in enumerate(lines, 1) if l.startswith("## ")]
    titles = [h[1] for h in headings]
    for t in set(titles):
        if titles.count(t) > 1:
            fails.append(f"重复章节: {t}")
    for idx, (ln, title) in enumerate(headings):
        end = headings[idx + 1][0] - 1 if idx + 1 < len(headings) else len(lines)
        body = [l for l in lines[ln:end] if l.strip()]
        if not body:
            fails.append(f"L{ln}: 空章节 {title}")

    bullets = [l for l in lines if re.match(r"^\s*[-*]\s+\S", l)]
    if len(bullets) > max_rules:
        fails.append(f"规则条数 {len(bullets)} 超过上限 {max_rules} —— 合并同主题或把细节迁到链接文档")
    if len(lines) > max_lines:
        fails.append(f"总行数 {len(lines)} 超过上限 {max_lines}")

    for s in REQUIRED_SECTIONS:
        if f"## {s}" not in titles:
            fails.append(f"缺少必备章节: ## {s}")

    if "本项目私有 Gotchas" in text:
        fails.append("出现「本项目私有 Gotchas」—— 动态坑点必须写进 progress.txt")
    if "## 界面与交付" in titles and not all(k in text for k in ("判据", "反例")):
        fails.append("界面与交付缺少判据/反例 —— 规则不可判定")
    if "progress.txt" not in text and "长期记录" not in text:
        warns.append("未见长期记录指向 —— 动态内容无处可写")

    for l in bullets:
        if any(k in l for k in ("判据", "反例", "自检")):
            continue
        strong = [w for w in VALUE_STRONG if w in l]
        weak = [w for w in VALUE_WEAK if w in l]
        if strong:
            warns.append(f"价值句（缺判据）: {l.strip()[:40]}… 含「{'、'.join(strong)}」")
        elif len(weak) >= 2:
            warns.append(f"价值句（缺判据）: {l.strip()[:40]}… 含「{'、'.join(weak)}」")

    for phrase in LEGACY_PHRASES:
        if phrase in text:
            warns.append(f"旧版措辞「{phrase}」—— 改写成判据 + 反例 + 自检")

    if text.count("```") % 2:
        warns.append("代码块数量为奇数 —— 检查围栏是否闭合")
    return fails, warns


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("target", nargs="?", default="AGENTS.md")
    parser.add_argument("--max-rules", type=int, default=25)
    parser.add_argument("--max-lines", type=int, default=60)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    target = Path(args.target)
    path = target / "AGENTS.md" if target.is_dir() else target
    if not path.exists():
        print(f"FAIL  找不到 {path}")
        sys.exit(1)

    fails, warns = lint(path, args.max_rules, args.max_lines)
    for f in fails:
        print(f"FAIL  {f}")
    for w in warns:
        print(f"WARN  {w}")
    if not fails and not warns:
        print("PASS  未发现问题")
    bad = len(fails) + (len(warns) if args.strict else 0)
    print(f"\n{len(fails)} fail / {len(warns)} warn")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
