#!/usr/bin/env python3
"""agents-md 结构检查。用法：python3 evals/check.py（仅标准库，改动 skill 后先跑）。"""
import json, re, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
fails = []
def check(name, ok):
    print(('PASS  ' if ok else 'FAIL  ') + name)
    if not ok: fails.append(name)

skill = (root / 'SKILL.md').read_text(encoding='utf-8')
fm = re.match(r'^---\n(.*?)\n---', skill, re.S)
fm = fm.group(1) if fm else ''
name = re.search(r'^name:\s*(\S+)', fm, re.M)
check('frontmatter name == 目录名', bool(name) and name.group(1) == root.name)
check('SKILL.md 路由指向全部 references',
      all(f'references/{r}.md' in skill for r in ('discovery', 'interview', 'writing', 'ux-delivery', 'coding-guidelines', 'gotchas')))
check('SKILL.md 无旧正文残留', '渲染生成全新项目' not in skill and '条目治理（写坑时强制执行）' not in skill)

zh = (root / 'assets/AGENTS.template.zh-CN.md').read_text(encoding='utf-8')
en = (root / 'assets/AGENTS.template.en.md').read_text(encoding='utf-8')
check('中文基线精简四节且 ≤42 行（防废话膨胀）',
      all(k in zh for k in ('## 项目入口', '## 工作原则', '## 安全边界', '## 验证与维护')) and len(zh.splitlines()) <= 42)
check('中文基线融合上下文成本、核心编码准则与两条用户硬规则',
      all(k in zh for k in ('先定位再读取', '最小改动', '先定验收再交付', '删多余、重设计', '三方体验')))
check('两条基线都要求「不确定先问、给选项、不猜」',
      all(k in zh for k in ('先问再动手', '2–3 个具体选项', '反例')) and
      all(k in en for k in ('Ask before acting', '2–3 concrete options', 'Counter-example')))

def rule_line(text, key):
    return next((l for l in text.splitlines() if l.startswith('- **') and key in l), '')
check('两条用户硬规则带判据，不是口号',
      all('判据' in rule_line(zh, k) for k in ('删多余、重设计', '三方体验')) and
      all('Test:' in rule_line(en, k) for k in ('Cut the noise', 'Three-way experience')))
check('中文基线含只读边界与 progress.txt 动态分离', all(k in zh for k in (
    '只读与动态分离（防膨胀）', '一律禁止自动修改或追加', 'progress.txt', '按需读取末尾最近记录', '只在回复末尾提醒用户')))
check('英文基线精简四节且 ≤42 行（防废话膨胀）',
      all(k in en for k in ('## Project Entry Points', '## Working Principles', '## Safety Boundaries', '## Verification and Maintenance')) and len(en.splitlines()) <= 42)
check('英文基线含只读边界与 progress.txt 动态分离', all(k in en for k in (
    'Read-only boundary & dynamic log separation', 'never auto-edit or auto-append', 'progress.txt', 'recent tail on demand', 'wait for user approval')))
check('英文基线含核心编码准则与两条用户硬规则', all(k in en for k in (
    'Locate before reading', 'Minimum change', 'Verify against criteria',
    'Cut the noise, redesign if needed', 'Three-way experience')))

cg = (root / 'references/coding-guidelines.md').read_text(encoding='utf-8')
check('coding-guidelines 双语块齐全且注明新建不重复插入',
      '## 中文块' in cg and '## English block' in cg and '不要' in cg and '重复' in cg)
check('coding-guidelines 不覆盖安全/验证声明', '安全边界' in cg and '验证' in cg)

ux = (root / 'references/ux-delivery.md').read_text(encoding='utf-8')
check('ux-delivery 含正文条款、按类型去重通用库与落地提示',
      '正文条款' in ux and '通用高频 Gotchas' in ux and '落地提示' in ux)
check('ux-delivery 极致精简（≤30 行）且无重复 Gotchas 复读',
      len(ux.splitlines()) <= 30 and '条目数量与有效期治理' not in ux and '【现象】：前端验收无限循环' not in ux)
check('ux-delivery 含渐进式披露布局完整规范', all(k in ux for k in (
    '渐进式披露布局', 'Progressive Disclosure', '禁用「隐藏式布局」',
    '上下文智能匹配', '临时弹出', '常驻面板', '可发现性与无障碍')))
check('ux-delivery 含选择优先输入兜底', all(k in ux for k in (
    '选择优先，输入兜底', '省市区级联', '快捷项', '步进器', 'one-time-code', '安全例外')))
check('ux-delivery 含分割尽量不靠线规范', all(k in ux for k in (
    '分割尽量不靠线', '留白分割', '面块分割', '虚线', '斑马纹', '控件状态')))
check('ux-delivery 只给判据与模式，规格交项目定',
      '只给判据与模式' in ux and '例：' in ux and '≤5 平铺' not in ux)
check('ux-delivery 冗余判定建立在代码层面', all(k in ux for k in ('代码层面', '代码注释', '不只在截图里')))

wm = (root / 'references/writing.md').read_text(encoding='utf-8')
check('writing.md 要求每条规则可判定（判据/反例/自检）',
      '让每条规则可判定' in wm and all(k in wm for k in ('判据', '反例', '自检')))
check('writing.md 有预算与排序、且禁止新建 CLAUDE.md',
      '预算与排序' in wm and '25 条' in wm and '不新建' in wm)
check('writing.md 保留零废话原则并新增基线体检',
      '零废话原则' in wm and '基线体检' in wm)
check('SKILL.md 不重复 writing.md 的细则（预算/判据只留指针）',
      all(k not in skill for k in ('25 条', '60 行', '价值陈述', '绝不留「无」占位')))
iv = (root / 'references/interview.md').read_text(encoding='utf-8')
check('interview.md 已确立偏好可跳过、且与生成条款一致',
      '已确立的偏好直接跳过' in iv and '就是这套问法' in iv)
check('ux-delivery 解释性条款本身可判定（判据+反例+自检）',
      all(k in ux for k in ('判据：', '反例：', '自检：')) and '禁堆次要标签' not in ux)

gc = (root / 'references/gotchas.md').read_text(encoding='utf-8')
check('gotchas.md 支持按类型去重导入（无匹配不生成空章节）',
      '界面与交付' in gc and '不生成 `## 通用高频 Gotchas` 章节' in gc and '非 UI' in gc)
check('gotchas.md 采用动静分离（progress.txt）且禁止自动改 AGENTS.md', all(k in gc for k in (
    '动静分离', 'progress.txt', '禁止 AI 自动追加或修改', '不在 `AGENTS.md` 里新建', '按需读取', '经用户明确确认后再改')))
check('gotchas.md 有隔离约束', '隔离' in gc)
check('gotchas.md 有 progress.txt 体积上限与重建策略', '150 行' in gc and '重建' in gc)
check('gotchas.md 有「违反两次才升格、只改写不加条」机制', '违反两次' in gc and '不允许' in gc)

lint = root / 'scripts/lint_agents_md.py'
lint_text = lint.read_text(encoding='utf-8') if lint.exists() else ''
check('scripts/lint_agents_md.py 存在且支持预算与空占位检查',
      lint.exists() and all(k in lint_text for k in ('--max-rules', '空占位', '本项目私有 Gotchas')))
check('lint 收窄价值词并识别旧版措辞',
      'VALUE_STRONG' in lint_text and '旧版措辞' in lint_text and 'VALUE_WEAK' in lint_text)

check('SKILL.md 含首日模式、选项卡与审计体检', all(k in skill for k in ('首日模式', '选项卡', '基线体检')))
check('SKILL.md 声明不新建 CLAUDE.md', '不新建' in skill and 'CLAUDE.md' in skill)
check('SKILL.md 第五节把交付清单交给 writing.md，不重复陈述',
      'references/writing.md' in skill and '评审与交付' in skill)
check('LICENSE 存在且为完整 MIT 正文', (root / 'LICENSE').exists() and all(
    k in (root / 'LICENSE').read_text(encoding='utf-8')
    for k in ('MIT License', 'Permission is hereby granted', 'WITHOUT WARRANTY OF ANY KIND')))
readme = (root / 'README.md').read_text(encoding='utf-8')
check('无硬编码条款数（6-bullet / 6 条要点）',
      '6-bullet' not in skill and '6 条' not in ux and '6 条要点' not in readme)
ev = json.loads((root / 'evals/evals.json').read_text(encoding='utf-8'))
check('evals skill_name == 目录名', ev.get('skill_name') == root.name)
check('evals ≥6 条且含精简只读边界与 progress.txt 分流用例', len(ev.get('evals', [])) >= 6
      and all(e.get('prompt') and e.get('assertions') for e in ev['evals'])
      and any('progress.txt' in e.get('expected_output', '') and '只读边界' in e.get('expected_output', '') for e in ev['evals']))
cases = ev.get('evals', [])
check('evals 每条用例都有可机器判定的断言',
      all(c.get('checks') and ({'file', 'unchanged', 'stdout_contains'} & set(c['checks'])) for c in cases)
      and all(set(c['checks']) <= {'file', 'must_contain', 'must_not_contain', 'unchanged', 'stdout_contains'} for c in cases))
check('evals 用例名称唯一且有 files 映射', len({c.get('name') for c in cases}) == len(cases)
      and all(isinstance(c.get('files', {}), dict) for c in cases))
check('evals/run.py 存在且 dry-run 可用（结构层）', (root / 'evals/run.py').exists()
      and 'must_contain' in (root / 'evals/run.py').read_text(encoding='utf-8'))
check('两条基线含「重复即规格」归并条款',
      '重复即规格' in zh and 'Repetition is a spec' in en)
check('重复规格有归并指针与沉淀提问（不抄清单）',
      '重复规格只写指针' in wm and '规格在多处重复' in iv and '唯一来源' in iv)

print(f"\n{len(fails)} failed" if fails else "\nall checks passed")
sys.exit(1 if fails else 0)
