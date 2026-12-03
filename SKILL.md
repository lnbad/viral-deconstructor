---
name: viral-deconstructor
description: 把任何「想复现」的内容——爆款文案、神级 AI 回答、提示词片段，或一条短视频——逆向拆解成结构化「配方」，反推可复用的 prompt 与创作模板。用户想让 AI 拆解/分析/模仿某条爆款内容、想知道某段文案或提示词背后是怎么写的、想复刻一条视频的脚本与运镜节奏时使用。支持文本管线（文案/标题/脚本/prompt/AI 回答/Agent 行为）与视频管线（脚本+旁白+画面+运镜+剪辑节奏+情绪曲线），可联动本地 Ollama 或即梦 seedance 做复现验证。
license: MIT. See LICENSE
agent_created: true
metadata:
  author: WorkBuddy
display_name: "爆款逆向工程"
display_name_en: "Viral Deconstructor"
description_zh: "把爆款文案、神级 AI 回答或短视频拆成结构化配方，反推可复用 prompt 与创作模板。"
description_en: "Reverse-engineer viral copy, great AI outputs, or short videos into structured recipes with reusable prompts and templates."
visibility: "public"
---

# 爆款内容逆向工程（Viral Deconstructor）

把任何「牛、想复现」的内容拆成结构化配方，反推可复用的 prompt 与创作模板。目标是**学方法、不抄内容**。

## 安全边界

- 逆向只提取**结构、方法、语气模式**，不逐字复刻原文，不洗稿。
- 输出的是「参数化模板 + 方法论」，不产出与原文雷同的成品；用户要公开发布时，提醒其保持原创、规避版权与肖像权风险。
- 视频中的真人画面、BGM、字体等素材仅作分析对象，不复制、不去水印、不提取受版权保护的素材。

## 核心工作流

按顺序执行六步。步骤 2 按内容形态分流，步骤 3—6 两条管线共用。

1. **判断内容形态**：输入是纯文本（文案/标题/脚本/prompt/AI 回答）、视频文件/链接，还是图文混合。
2. **路由到管线**：文本 → 文本管线；视频 → 视频管线（先三路并行预处理，再合并分析）。
3. **结构化拆解**：按 `references/dimensions.md` 的维度表逐项拆，每项给出「观察 + 证据 + 可复用结论」。
4. **产出配方资产**：生成可复用 prompt、参数化模板；视频额外产出分镜脚本与运镜/剪辑说明。
5. **复现验证**：换一个主题用配方试跑，比对与原作的相似度，迭代调参。
6. **输出配方报告**：按 `references/prompt_templates.md` 的报告模板输出，先结论后细节。

## 文本管线

适用对象：爆款文案、小红书/公众号/短视频标题与脚本、一段神级 AI 回答、别人分享的 prompt、某个 Agent 的行为。

拆解维度（完整定义见 `references/dimensions.md`）：钩子、结构、人设语气、句式节奏、情绪曲线、收尾 CTA、发布层（标题/封面文案）。

执行要点：

- 直接用大模型逐段标注，不做外部调用。
- 每拆出一个「配方点」，同步写成一句可复用的 prompt 片段。
- 区分「可参数化的骨架」与「不可复制的原句」：骨架进模板，原句只作风格参照，不直接搬运。
- 拆 prompt 时，逆向出它的隐含约束、角色设定、输出格式要求与反例规避规则。

## 视频管线

适用对象：短视频、口播、剧情片段、AI 生成视频。

先做三路并行预处理（运行 `scripts/video_prep.py` 一次完成）：

- **抽帧**：ffmpeg 按场景切变抽关键帧，输出帧图片 + 时间戳。
- **抽音轨**：ffmpeg 提取音轨为音频文件。
- **元数据**：ffprobe 读时长、分辨率、fps、帧数。

再合并分析：

- **画面**：用图像理解工具逐帧读关键帧，标注景别、构图、主体、运镜变化（结合相邻帧判断推拉摇移）。
- **脚本/旁白**：用语音转写工具转写音轨得到旁白文本，再走文本管线拆语言层。
- **节奏**：用帧时间戳算镜头时长与切点，结合音轨判断卡点与情绪推进。

拆解维度：脚本/旁白（文字层）、画面（景别/构图）、运镜、剪辑节奏、情绪曲线（BGM/音效）、发布层（标题/封面/话题）。

## 产出物

每次拆解输出四样（模板见 `references/prompt_templates.md`）：

1. **配方报告**：结构化拆解，逐维度「观察 + 证据 + 结论」。
2. **可复用 prompt**：逆向出的生成指令，可直接粘贴复用。
3. **参数化模板**：用占位符标注可替换部分，换主题即可量产。
4. **分镜脚本（仅视频）**：镜号 + 景别 + 运镜 + 时长 + 台词 + 情绪，可直接喂给 seedance 等工具复现。

## 复现验证

- 用配方 + 新主题试跑一次，比对「结构/语气/节奏」与原作的相似度。
- 本机可用 Ollama（`http://127.0.0.1:11434`）试跑文本配方；视频可用即梦 seedance 按分镜脚本生成。
- 相似度不足时，定位偏差维度（钩子不够狠？节奏太慢？），回到步骤 3 修正配方后重试。

## 模块路由

拆解时按需加载对应模块，不一次加载全部：

| 场景 | 加载模块 |
|---|---|
| 拆文本/文案/标题/脚本 | `references/dimensions.md` + `references/text-playbook.md` + `references/platforms.md` + 对应 `references/platforms/<平台>.md` |
| 拆视频/分镜/运镜/节奏 | `references/dimensions.md` + `references/video-playbook.md` + `references/platforms.md` + 对应 `references/platforms/<平台>.md` |
| 复现生成（AI 视频） | `references/ai-video-prompts.md` |
| 逆向 prompt / 复刻 Agent | `references/prompt-reverse-engineering.md` |
| 产出报告/模板 | `references/prompt_templates.md` |
| 参考完整拆解示范 | `references/case-studies.md` |
| 复现验证 / A/B / 迭代 | `references/verification.md` |
| 视频预处理 | 运行 `scripts/video_prep.py` |
| 视频换角色复刻 | `references/video-role-swap.md` |
| 拆具体垂类（带货/口播/剧情等） | `references/genres.md` |
| 避坑/自查/FAQ | `references/pitfalls.md` |

### 模块清单

- `references/dimensions.md` — 拆解维度表与相似度评分标准。
- `references/text-playbook.md` — 文本深度手册：钩子/结构/人设/节奏/情绪/CTA/标题公式库。
- `references/video-playbook.md` — 视频深度手册：景别/构图/运镜/剪辑/转场/情绪/分镜方法论。
- `references/ai-video-prompts.md` — AI 视频提示词库：景别/运镜/风格词汇与分镜转提示词。
- `references/prompt-reverse-engineering.md` — 提示词逆向方法论：六步骤与线索清单。
- `references/platforms.md` — 平台速查总纲：6 平台调性/钩子/结构速查表。
- `references/platforms/` — 平台深度手册：redbook / douyin / wechat / zhihu / bilibili / weibo 各自独立手册。
- `references/case-studies.md` — 完整拆解案例示范。
- `references/verification.md` — 复现验证与 A/B 方法论。
- `references/prompt_templates.md` — 报告/模板/分镜/prompt 模板库。
- `references/genres.md` — 垂类场景库：带货/口播/剧情/知识科普/情感/职场。
- `references/video-role-swap.md` — 视频一比一换角色复刻方法论。
- `references/pitfalls.md` — 常见误区、版权红线、自检清单、FAQ。
- `scripts/video_prep.py` — 视频预处理：抽帧 + 抽音轨 + 读元数据。
- `universal.md` — 跨平台超级提示词：任何对话型 AI 粘贴即用（ChatGPT/Gemini/Kimi/豆包等）。
- `INSTALL.md` — 多平台安装与使用说明（WorkBuddy/Claude Code/Cursor/Coze/Dify 等）。
- `platform-adapters/cursor.md` — Cursor 规则文件（.cursorrules 适配）。
- `platform-adapters/coze-dify.md` — Coze/Dify 工作流拆解方案。

## 跨平台使用

本 skill 的核心方法论（`references/` 目录）是纯 Markdown，平台无关。若用户想在**其他 Agent 平台**使用：

- 纯对话平台（ChatGPT/Gemini/Kimi/豆包等）：让用户把 `universal.md` 里的【超级提示词】整段粘贴即可，无需安装。
- Claude Code / Cursor / Coze / Dify 等：指引用户阅读 `INSTALL.md` 对应章节。
