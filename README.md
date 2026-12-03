# 爆款内容逆向工程 · Viral Deconstructor

> 把任何「想复现」的内容——爆款文案、神级 AI 回答、提示词片段，或一条短视频——逆向拆解成结构化「配方」，反推可复用的 prompt 与创作模板。核心原则：**学方法、不抄内容**。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## 这是什么

`viral-deconstructor` 是一个**跨平台**的内容逆向工程工具，核心方法论（5 万多字）是纯 Markdown，配合一个入口文件，可运行在几乎所有主流 AI Agent 上。它提供两条内容逆向管线：

- **文本管线**：拆解爆款文案、标题、脚本、神级 AI 回答、别人的 prompt、Agent 行为。
- **视频管线**：抽帧 + 抽音轨 + 读元数据，拆解画面、运镜、剪辑节奏、脚本、情绪曲线。

每次拆解输出四样资产：**配方报告、可复用 prompt、参数化模板、分镜脚本**（视频）。

## 快速开始

**最简方式（任何 AI 都行）**：打开 `universal.md`，把其中的【超级提示词】整段粘贴给 ChatGPT / Gemini / Kimi / 豆包 / 通义 / 文心，再把你想拆解的内容一起发过去，即可得到配方报告。

**完整方式（原生 skill 体验）**：按平台安装，见 [`INSTALL.md`](INSTALL.md)。

## 支持的平台

| 平台 | 入口 | 方式 |
|---|---|---|
| WorkBuddy | `SKILL.md` | 复制到 `~/.workbuddy/skills/` |
| Claude Code / Desktop | `SKILL.md` | 复制到 `~/.claude/skills/` |
| Cursor | `.cursorrules` | 用 `platform-adapters/cursor.md` |
| Kimi / 通义 / 豆包 / 文心 | 常用语 / 智能体 | 用 `universal.md` 超级提示词 |
| ChatGPT / Gemini | Custom Instructions | 用 `universal.md` 超级提示词 |
| Coze / Dify | 知识库 + 工作流 | 按 `platform-adapters/coze-dify.md` 拆解 |

详细安装步骤见 [`INSTALL.md`](INSTALL.md)。

## 使用示例

- 「帮我拆解这篇爆款小红书文案，反推可复用模板」
- 「这条视频为什么火，拆一下它的脚本和运镜节奏」
- 「分析这个 prompt 是怎么设计的，帮我复现同款风格」
- 「把这个视频的骨架照搬，换成另一个角色，一比一复刻」

## 依赖

- **文本管线**：无额外依赖。
- **视频管线**：需要 `ffmpeg` / `ffprobe`（见 `INSTALL.md`）。

## 目录结构

```
viral-deconstructor/
├── SKILL.md                    核心工作流（Anthropic Agent Skills 标准）
├── universal.md                ★ 跨平台超级提示词（任何 AI 粘贴即用）
├── INSTALL.md                  ★ 多平台安装与使用说明
├── README.md                   项目总说明
├── LICENSE                     MIT
├── workbuddy.json              WorkBuddy 附加元数据（其他平台可忽略）
├── references/                 ★ 核心知识库（5 万字方法论，平台无关）
│   ├── dimensions.md           拆解维度表 + 相似度评分
│   ├── text-playbook.md        文本深度手册（钩子/结构/人设/节奏/情绪/CTA/标题）
│   ├── video-playbook.md       视频深度手册（景别/构图/运镜/剪辑/分镜）
│   ├── ai-video-prompts.md     AI 视频提示词库
│   ├── video-role-swap.md      视频一比一换角色复刻
│   ├── prompt-reverse-engineering.md  提示词逆向方法论
│   ├── platforms.md            6 大平台总纲
│   ├── platforms/              6 大平台各自深度手册
│   ├── genres.md               垂类（带货/口播/剧情/科普/情感/职场）
│   ├── case-studies.md         完整拆解示范
│   ├── verification.md         复现验证 + A/B
│   ├── pitfalls.md             误区 + 版权红线 + FAQ
│   └── prompt_templates.md     报告/模板/分镜模板库
├── scripts/
│   └── video_prep.py           视频预处理（抽帧 + 抽音轨 + 元数据）
└── platform-adapters/          ★ 各平台适配文件
    ├── cursor.md               Cursor 规则文件
    └── coze-dify.md            Coze / Dify 工作流拆解方案
```

## License

MIT
