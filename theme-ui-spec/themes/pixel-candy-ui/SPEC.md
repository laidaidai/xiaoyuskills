# 像素糖果风（Pixel Candy UI）

原创通用主题：只沉淀设计语言与组件规则，不绑定任何具体产品，也不复制第三方项目的代码、图标、字体文件与素材。

## 1. 风格气质

- 气质：离线阅读器 + 像素糖果 + 轻新古典主义（candy pixel neo-brutalism）。
- 适合：笔记、阅读、学习训练、习惯打卡、个人工具类小程序。
- 不适合：高密度后台、严肃政务金融、霓虹赛博、强拟物/玻璃拟态展示页。
- 关键体感：2px 深色描边、3px 无模糊硬阴影、小圆角、按下时按钮右下移动、模块用糖果色区分、数字和标签使用等宽感字体。

## 2. 主题与变体

- `light`：默认浅色，薄荷奶油底 + 白色面板 + 深绿描边。
- `dark`：深墨绿底 + 深面板 + 柔和糖果色。
- 小程序映射：`data-theme` 改为 `page` 或全局 `app.globalData.theme`；CSS 变量在小程序中落到 `page { --... }` 或全局样式类。

## 3. 核心 Token

浅色：

- 背景 `--bg: #F1F9F6`，次背景 `--bg-2: #E4F3EC`
- 面板 `--panel: #FFFFFF`，次面板 `--panel-2: #F0F9F5`
- 墨色 `--ink: #2C3A36`，弱化 `--muted: #7B918A`
- 描边 `--line: #3C5A53`，强调面上文字 `--on-accent: #2E2545`
- 主按钮 `--primary: #FFD36B`，主强调 `--primary-2: #DFA52C`
- 糖果色：粉 `--pink: #FF9CB8` / `--pink-2: #EC6E96`；薄荷 `--mint: #57D9B6` / `--mint-2: #23A98D`；天蓝 `--sky: #6FB8F2` / `--sky-2: #3E8FD4`；葡萄 `--grape: #A9A0F2` / `--grape-2: #7C6CD6`；腮红 `--blush: #FFC3D4`
- 状态：成功 `--success: var(--mint-2)`，错误 `--danger: var(--pink-2)`，警告 `--warning: var(--sun-2)`，信息 `--info: var(--sky-2)`
- 阴影色 `--shadow-c: rgba(44,74,66,.16)`，硬影 `--shadow: 3px 3px 0 var(--shadow-c)`，按压 `--shadow-press: 1px 1px 0 var(--shadow-c)`
- 圆角 `--radius-xs: 2px`、`--radius-s: 3px`、`--radius-m: 6px`、`--radius-l: 8px`、`--radius-pill: 999px`；小程序按 1px ≈ 2rpx 换算
- 字体 `--font-sans: "MiSans", "PingFang SC", "Microsoft YaHei UI", system-ui, sans-serif`；数字标签 `--font-mono: Consolas, "Courier New", monospace`
- 正文 `--fs: 16px`，可调范围 13–22px，行高 1.75–1.95
- 触控目标不小于 44px，相邻可点元素间距不小于 8px

深色：

- `--bg: #101E1B`，`--bg-2: #162823`，`--panel: #1A2C27`，`--panel-2: #21352F`
- `--ink: #E4F1EC`，`--muted: #8FAAA2`，`--line: #5C8A7F`
- 糖果色暗色版：粉 `#F58CA9/#E4708D`，薄荷 `#4FD3AE/#35B794`，黄 `#F6C85F/#D9A233`，蓝 `#6FB0E8/#4A8FC9`，葡萄 `#A79CE8/#8172CE`，腮红 `#B4738A`
- `--shadow-c: #08120F`

## 4. 背景与氛围

- 浅色底叠加两团径向光（左上薄荷、右上天蓝）和 14px 点阵 `radial-gradient(var(--dot) 1.5px, transparent 1.5px)`。
- 深色底使用更弱的浅色点阵。
- 卡片内部可用 28px 斜向纹理，但透明度控制在 0.28 左右。
- 禁止用大面积噪点、扫描线、霓虹描边营造氛围。

## 5. 分类配色语义

业务分类固定分配糖果色，用于左侧色条、图标底、编号块、卡片圆点；同一分类在全站保持同色：

- 六色可选：`--sun`（黄）、`--sky`（天蓝）、`--mint`（薄荷）、`--grape`（葡萄）、`--pink`（粉）、`--blush`（腮红）。
- 分类超过六个时循环复用，并靠图标与文案区分；不要为单个分类临时调新颜色。

## 6. 组件规则

- 顶栏：sticky，白色面板，底部 2px 描边，品牌左侧，主导航中间，更新/主题按钮右侧；移动端导航换行到第二行。
- 导航：默认透明，hover 露边框；激活态为 `--sun` 底 + 2px 边框 + 硬影。
- 按钮 `.pbtn`：粗体 14px，2px 边框，2px 小圆角，`3px 3px 0` 硬影；hover 上浮 1px，active 下沉 3px 并把阴影压到 1px；变体 ghost/pink/mint/sky/grape。
- 卡片：白色面板 + 2px 边框 + 6px 圆角 + 硬影；hover 轻微上浮，阴影可放大到 8px。
- 标签 `.tag`：11.5px 粗体，2px 边框，次面板底，等宽字体，用于分类/年份/编号等短标记。
- 筛选条：sticky，面板底，包含枚举下拉和关键词搜索；小程序中改为顶部筛选区 + 底部抽屉承载全部筛选。
- 分类卡：左侧 7px 色条，46px 色块图标，标题 + 数量副标题，12 段进度条，完成百分比。
- 内容卡：标题、分类色点、短标签、进度文本，两列桌面、一列移动端。
- 阅读头：sticky，返回、标题、字号、分类 tabs、渐变进度条。
- 阅读窄栏：居中窄栏（桌面 `--read-maxw: 860px`），章节/条目编号用 36px 色块，正文富文本；图片可点击放大。
- 选择与状态色：选中 `--sun`；成功/正确 `--mint` + ✔；失败/错误 `--pink` + ✘；其余选项 dim。
- 折叠详情区：虚线分隔，胶囊标题，默认收起，可按模式自动展开。
- 弹窗：顶部色带 ribbon，右上关闭，面板硬影 6px；更新弹窗带条纹进度条和日志区。
- Toast：底部居中，面板 + 硬影，1.6 秒消失。
- 空状态：3px 虚线边框，居中大图标和短文案，附主操作按钮。

## 7. 图标与插画

- 原创像素图标：16x16 或 40x40 网格，只用整数坐标矩形拼 SVG，`shape-rendering: crispEdges`。
- 可复用母题：书本吉祥物、分类符号、闪光、加载小动物；全部原创，不复制第三方像素素材。
- 图标颜色从 `--px-*` 变量读取，深浅主题自动切换。

## 8. 动效

- 页面进入 `pop` 0.22s；按钮按压 0.05–0.08s；定位闪光 1.1s；吉祥物漂浮 3.6s；加载跳动用 `steps(2)`。
- 所有动画尊重 `prefers-reduced-motion: reduce`，小程序中用 `wx.getSystemInfo` 或媒体查询降级。

## 9. 小程序移植规则

- tabBar 承载高频入口（如首页、分类、搜索、收藏），阅读/详情页为普通页面，用 `navigateTo` 进入。
- 无 hover：卡片点击态用 `hover-class`，长按收藏可用 `longpress`。
- sticky 顶栏改为自定义导航或页面内固定筛选条；字号等阅读设置放底部抽屉或右上角 `...` 菜单。
- 存储：`wx.getStorageSync/setStorageSync` 替代 localStorage；键名用统一应用前缀（如 `<app>.fav`、`<app>.recent`、`<app>.set`）。
- 数据：大体量内容不能整体塞进小程序包，放云存储/CDN 或云函数接口；当前内容、最近访问、收藏快照可本地缓存。
- 搜索：不要一次性加载全部索引，按分类分包懒加载或走云端检索，结果分页。
- 图片：`image` 组件 lazy-load，点击用 `wx.previewImage`。
- 富文本：正文用 `rich-text` 或后端转义后的安全渲染，禁止直接渲染不可信 HTML。