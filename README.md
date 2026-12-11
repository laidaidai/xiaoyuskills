# xiaoyuskills

一套个人维护的 Agent Skill 合集。每个目录是一个独立技能，遵循 `SKILL.md` 约定，纯 Markdown 描述工作流与领域规则，不需要构建，拷走就能用。

## 这个仓库解决什么问题

Agent 每次新会话都没有前一次的记忆。Skill 就是把**可复用的判断力**落成文件：一条稳定的工作流、一套领域规则、一批踩过的坑。装进技能目录后，遇到对应任务会自动触发，不用每次重新交代一遍背景。

## 技能清单

| 技能 | 作用 | 什么时候会触发 |
|---|---|---|
| [image-prompt-generator](#image-prompt-generator) | 生图母提示词生成器：从一批参考图提炼画风，产出可反复套用的变量化提示词模板 | "照着这套图写提示词""复刻这个画风""做一套下次能直接用的模板" |
| [ui-ux-pro-max](#ui-ux-pro-max) | UI/UX 设计智库：本地可检索的 80 种风格、194 组配色画像、74 组字体搭配、141 条体验准则 | 设计 / 审查 / 重构界面，选配色排版，做设计系统 |
| [theme-ui-spec](#theme-ui-spec) | 主题与前端规范：管理主题注册表、CSS 设计变量，约束布局与交互规范 | 选主题、导出 CSS 变量、写前端界面规范 |
| [animal-island-ui-style](#animal-island-ui-style) | 动物岛风格 UI：暖土色、胶囊形、3D 游戏按钮质感的 React 组件库用法 | 用 animal-island-ui 写页面；要"温馨岛屿风" |
| [agents-md](#agents-md) | 初始化或完善项目里的 AGENTS.md（中英双语基线 + 事实勘探 + 逐项确认） | 创建 / 补充 AGENTS.md，让新项目适配 Agent |
| [ask-me-more](#ask-me-more) | 需求澄清法：先勘察现状再逐轮提问，把模糊需求问成可执行决策 | "多问问我""别自己猜需求""先问清楚再动手" |
| [reverse-engineer-anything](#reverse-engineer-anything) | 逆向工程：原生程序、.NET、Electron/JS、固件、APK 的分析与还原 | "逆向这个""反编译""分析这个固件或扩展" |

## 逐个说明

### image-prompt-generator

把"一套图的画风"翻译成"一台可重复运转的机器"：固定画风、可换身份、可变姿态。

产出是一份母提示词模板，固定三层结构：使用层（变量速查表）、执行层（编号 01–26 的正文，只留变量）、附录层（换词说明、专项库、跑偏对策）。

内置 12 维风格解剖法、10 条实测失败模式（机位漂移、手势回归、注释污染等），以及 26 段空白骨架可直接复制。

```
image-prompt-generator/
├── SKILL.md
├── assets/master-template.md      26 段空白骨架
└── references/
    ├── style-anatomy.md           12 维风格解剖表
    ├── pitfalls.md                10 条实测失败模式
    └── examples.md                两套成品母提示词对照
```

### ui-ux-pro-max

本地可检索的 UI/UX 知识库：80 种可搜索风格（51 个可用）、194 组产品配色与推理画像、74 组字体搭配、141 条体验准则、105 个精选图标、20 组 GSAP 预设、25 种图表类型、23 个技术栈实现要点。

适合在"要设计 / 审查 / 修改界面"时调用，也适合回答"这个场景该用什么配色和排版"。

### theme-ui-spec

管理本地主题注册表，并统一 Web / H5 / 桌面 / 小程序的布局、交互与视觉规范。支持从 `data/` 下读取主题、tokens、recipes，导出 CSS 变量。

### animal-island-ui-style

`animal-island-ui` 是一个 React + TypeScript 组件库（43 个组件，仅依赖 naive-icons 与 dayjs，MIT）。这个 Skill 覆盖两种用法：在 React 项目里正常引入组件；或生成不依赖构建步骤的单文件 HTML 页面。

### agents-md

初始化或增补项目的 `AGENTS.md`：复用内置的中英文基线，先勘探项目事实再提问，保留用户已有措辞，删除规则前先确认。

### ask-me-more

不替用户脑补需求。先勘察项目现状、必要时联网补齐外部依据，再把模糊需求用选项卡逐轮问成可执行决策。适合高投入、返工成本高的任务开工前使用。

### reverse-engineer-anything

用 REA 对原生程序、.NET 程序集、Electron/JS、固件、浏览器扩展、APK 等做反编译、版本比对、架构还原；也可基于运行实例或抓包，为 Web 应用与 Linux 桌面应用生成 AgentEnv 环境包。

## 仓库结构

```
xiaoyuskills/
├── README.md
├── .gitignore
├── image-prompt-generator/
│   ├── SKILL.md            # 必需：frontmatter + 工作流
│   ├── references/         # 按需加载的参考资料
│   └── assets/             # 输出用的模板与素材
├── ui-ux-pro-max/
│   ├── SKILL.md
│   ├── data/               # 可检索的本地数据
│   ├── references/
│   └── scripts/
└── ...
```

约定：`SKILL.md` 是唯一入口，frontmatter 里的 `name` 与 `description` 决定何时被触发；其余目录都是按需加载的资源，不占上下文。

## 安装

技能目录的位置取决于运行环境，常见的是 `~/.agents/skills` 或 `~/.claude/skills`，具体以各自的文档为准。下面以 `~/.agents/skills` 为例。

### 方式一：克隆 + 软链接（推荐，可随时 `git pull` 更新）

```bash
git clone https://github.com/laidaidai/xiaoyuskills.git ~/skills

mkdir -p ~/.agents/skills
for d in ~/skills/*/; do
  [ -f "$d/SKILL.md" ] && ln -sfn "$d" ~/.agents/skills/"$(basename "$d")"
done
```

只想装其中几个，就单独链：

```bash
ln -sfn ~/skills/image-prompt-generator ~/.agents/skills/image-prompt-generator
```

### 方式二：直接放到技能目录

```bash
git clone https://github.com/laidaidai/xiaoyuskills.git ~/.agents/skills
```

### 方式三：只取一个技能

```bash
git clone --depth 1 https://github.com/laidaidai/xiaoyuskills.git /tmp/xiaoyuskills
cp -R /tmp/xiaoyuskills/image-prompt-generator ~/.agents/skills/
```

### Windows

```powershell
git clone https://github.com/laidaidai/xiaoyuskills.git "$HOME\skills"

New-Item -ItemType SymbolicLink -Path "$HOME\.agents\skills\image-prompt-generator" `
  -Target "$HOME\skills\image-prompt-generator"
```

> 符号链接在 Windows 上需要开发者模式或管理员权限；不方便时改用 `Copy-Item -Recurse` 直接复制。

## 使用

装好之后不需要手动加载。在对话里说出对应场景，Agent 会自行匹配并读取 `SKILL.md`；也可以精确点名：

- "用 image-prompt-generator 照着这几张图写一套提示词"
- "用 ui-ux-pro-max 帮我定这套后台的配色和字体"
- "多问问我" → 触发 ask-me-more

想确认是否装好，问一句"我有哪些 skill"即可。

## 更新

```bash
cd ~/skills && git pull
```

软链接指向的是同一份目录，无需重新链接。

## 新增一个技能

1. 建目录，写 `SKILL.md`，frontmatter 只要两个字段：`name`、`description`
2. `description` 里写清**做什么**和**什么时候用**——它是唯一的触发依据
3. 正文控制在 500 行内；细节拆到 `references/`，输出用的模板放 `assets/`
4. 不要塞 README、CHANGELOG 之类的附属说明，一个 Skill 只需要能干活的信息
5. 提交前自检：正文里有没有中文注释混进 prompt、有没有重复三遍以上的禁令

## 许可与致谢

部分技能来自第三方，版权归原作者：

| 技能 | 作者 | 许可 |
|---|---|---|
| agents-md | StoneLL1 | MIT |
| reverse-engineer-anything | morluto | MIT |
| animal-island-ui-style | 基于 animal-island-ui 组件库 | MIT |
| ui-ux-pro-max | 上游开源项目 | 见技能内说明 |

其余（image-prompt-generator、theme-ui-spec、ask-me-more）为本仓库自有内容。

各技能目录内的 `LICENSE` 或 `法律说明.md` 优先于本表。
