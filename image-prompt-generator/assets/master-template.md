```text
{{ENGLISH_NAME}} MASTER PROMPT
{{中文名称}}母提示词

<<< 交付前删除所有以 <<< 开头的行。>>

【01 TASK / 任务】

Create a single-character {{MEDIUM}} illustration.

Character: {{CHARACTER_NAME}}
from: {{SOURCE}}

{{ONE_LINE_CONCEPT}}
<<< 功能：一句话说清画面里有什么 + 读者第一眼感到的情绪。不超过两行。>>

【02 CORE STYLE LOCK / 核心画风锁定】

The illustration must use the following visual language:

{{VISUAL_LANGUAGE_LIST}}
<<< 功能：12~16 条并列的视觉事实，每条一行、以逗号结尾。只写能看见的东西（线条材料、颜色、比例、留白、质感），不写情绪形容词。>>

The drawing should feel like:

{{PROCESS_METAPHOR}}
<<< 功能：用"谁用什么工具做什么"的比喻锚定工艺。例：one artist, one thick black marker, one sheet of paper.>>

The image must NOT look like:

{{NEGATIVE_ANCHORS}}
<<< 功能：3~5 个最近邻的"错误画风"，要具体到行业品类（商业海报 / 3D 渲染 / 矢量插画 / 角色设定表）。这是风格的第一道栅栏。>>

【03 STYLE PRIORITY / 风格优先级】

{{PRIORITY_1}} HAS HIGHER PRIORITY THAN {{PRIORITY_1_COUNTERPART}}.
<<< 功能：3~5 条比较级，把抽象偏好变成可判定的取舍。第一条必须是命门。>>

{{PRIORITY_2}}
{{PRIORITY_3}}
{{PRIORITY_4}}

If a detail does not help:

{{SERVING_GOALS}}

remove it.

{{SHORT_COMMAND}}
<<< 功能：一句短命令收束本节。例：PAINT LESS. DESIGN LESS. SIMPLIFY MORE.>>

【04 {{KILLER_LOCK_NAME}} / 命门锁定】

{{KILLER_RULE_SENTENCE}}
<<< 功能：全篇最重要的一段。用"结果清单"写，3~5 条，每条都是可被眼睛验证的后果，不是形容词。>>

Camera / material spec: {{KILLER_VARIABLE}}

Allowed:

{{KILLER_ALLOWED}}

Do NOT use:

{{KILLER_FORBIDDEN}}

【05 COMPOSITION & CROP / 构图与裁切】

Default composition:

{{COMPOSITION_DEFAULT}}

Character should occupy approximately:

{{CANVAS_RATIO}} of canvas height.

Keep:

{{KEEP_LIST}}

Crop spec: {{FRAMING}}

Avoid:

{{AVOID_LIST}}

【06 PROPORTION SYSTEM / 比例系统】

Use {{PROPORTION_NAME}} proportions.

Default proportion:

approximately {{HEAD_COUNT}} heads tall.

Characteristics:

{{PROPORTION_CHARACTERISTICS}}

Not {{WRONG_PROPORTION_A}}.
Not {{WRONG_PROPORTION_B}}.

{{BODY_TYPE_RULE}}

【07 LINE QUALITY / 线条质感】

Use:

{{LINE_POSITIVE_LIST}}
<<< 功能：线条材料 + 线宽 + 抖动程度 + 断续 + 内外轮廓的差异。>>

Do NOT use:

{{LINE_NEGATIVE_LIST}}

【08 COLOR LOGIC / 色彩逻辑】

Use only:

{{COLOR_COUNT}} dominant colors.

Color handling:

{{FILL_LIST}}

Maximum shading:

{{SHADING_LIMIT}}

Do NOT use:

{{COLOR_FORBIDDEN}}

Colors should feel:

{{COLOR_FEELING}}

【09 FACE DESIGN / 脸部】

{{FACE_FEATURES}}

{{FACE_RULE}}

Avoid:

{{FACE_AVOID}}

【10 {{DETAIL_FOCUS_NAME}} / 细节预算区】

{{DETAIL_FOCUS_INTRO}}
<<< 功能：每张图只能有一个高细节区，其余全部简化。把细节预算集中声明出来，模型才知道往哪用力。>>

Each {{DETAIL_UNIT}} should be:

{{DETAIL_SPEC_LIST}}

Do NOT use:

{{DETAIL_FORBIDDEN}}

【11 TEXTURE & MARK-MAKING / 材质与笔痕】

{{TEXTURE_LIST}}
<<< 功能：纸感、颗粒、网点、飞白、笔压痕迹。这一节决定"手工感"是否成立。>>

Allow:

{{TEXTURE_ALLOWED}}

【12 IDENTITY VARIABLES / 角色识别变量】

The character must remain clearly recognizable through:

{{IDENTITY_FIELDS}}
<<< 功能：4~7 个字段，每个字段占一行，格式为 Name: {{VAR}}。身份识别只能靠剪影 + 两三个强形状。>>

【13 {{SURFACE_NAME}} / {{SURFACE_CN}}

{{SURFACE_RULES}}
<<< 功能：头发、金属、布料这类最容易画过头的表面。一律"大块形状 + 一条干净曲线闭合 + 几笔方向线"。>>

Do NOT use:

{{SURFACE_FORBIDDEN}}

【14 PERSONALITY VARIABLES / 性格变量】

Personality: {{PERSONALITY_1}}, {{PERSONALITY_2}}, {{PERSONALITY_3}}, {{PERSONALITY_4}}.

{{PERSONALITY_RULE}}
<<< 功能：明确"性格必须从姿态和视线读出来"。3~4 个词即可，多了会失焦。>>

【15 POSE & GESTURE / 姿态与手势】

Pose: {{HAND_GESTURE}}

Arm topology: {{ARM_TOPOLOGY}}

Shoulder line: {{SHOULDER_LINE}}

Head direction: {{HEAD_TILT}}

Silhouette: {{SILHOUETTE_TYPE}}

Prop placement: {{PROP_PLACEMENT}}

Gesture priority:

{{GESTURE_DEFAULT_LIST}}
<<< 功能：先给 1~2 个"默认手势"，再给备选。只列名字没用，必须成对给手臂与肩线。>>

{{GESTURE_WARNING}}
<<< 功能：写出本风格下最容易滑向的错误手势及原因。>>

【16 INTENSITY LIMIT / 强度上限】

Keep the pose as {{STILLNESS_PHRASE}}.

Do NOT use:

{{INTENSITY_FORBIDDEN}}

Body language variation must come from:

{{VARIATION_SOURCES}}

【17 EXPRESSION / 表情】

Expression: {{EXPRESSION}}

{{EXPRESSION_RULE}}
<<< 功能：只给一个主表情，并声明不许叠加矛盾情绪。>>

【18 CHARACTER PALETTE / 人物配色】

Character palette: {{COLOR_1}}, {{COLOR_2}}, {{COLOR_3}}, {{COLOR_4}}.

{{PALETTE_RULES}}

【19 BACKGROUND / 背景】

{{BACKGROUND_MODE}}
<<< 功能：先定性——背景是"一张纸"还是"一个地方"。这一个判断决定后面所有规则。>>

Allow:

{{BACKGROUND_ALLOWED}}

Do NOT draw:

{{BACKGROUND_FORBIDDEN}}

Background spec: {{BG_SHAPE}}

【20 SMALL ELEMENTS / 小元素】

Add only {{ELEMENT_COUNT}} small elements: {{ELEMENT_1}}, {{ELEMENT_2}}, {{ELEMENT_3}}.

Allowed vocabulary:

{{ELEMENT_VOCABULARY}}

Rules:

{{ELEMENT_RULES}}
<<< 功能：数量上限 + 距离限制（不许靠近脸）+ 不许构成场景。>>

【21 TEXT IN IMAGE / 画面文字】

{{TEXT_SPEC}}

<<< 功能：不需要文字就把本节整段删掉，不要留空。需要时写清字体手写感、位置、字数上限、描边。>>

【22 SIMPLIFICATION RULES / 简化规则】

Keep only:

{{SIMPLIFY_KEEP}}

Remove:

{{SIMPLIFY_REMOVE}}

{{SIMPLIFY_RULE}}

【23 SERIES MODE / 系列模式】

Delete this section if you only need one image.

If this image belongs to a set, all images must share:

{{SERIES_SHARED}}

Consistency does NOT mean identical pose or identical expression.

Vary across the series through:

{{SERIES_VARY}}

Do not repeat the same {{REPEATED_MISTAKE}} in every image.

{{SERIES_SLOGAN}}

【24 FAILURE CONDITIONS / 画风失败条件】

The result is incorrect if it becomes:

{{FAILURE_CATEGORIES}}

It is also incorrect if:

{{FAILURE_SYMPTOMS}}

【25 NEGATIVE PROMPT / 负面提示词】

{{NEGATIVE_KEYWORDS}}
<<< 功能：与 24 同源的另一种语言，关键词逗号分隔、一行一个。允许与 24 重叠，其余段落不得再重复这些禁令。>>

【26 FINAL PASS & TARGET / 最终检查与目标】

Before finishing:

{{FINAL_CHECKLIST}}

Then simplify once more:

{{FINAL_SIMPLIFY}}

The first impression should be:

"{{IMPRESSION_1}}"

The second impression should be:

"{{IMPRESSION_2}}"

The third impression should be:

"{{IMPRESSION_3}}"

{{CLOSING_SLOGAN}}
```
