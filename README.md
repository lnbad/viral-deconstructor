# 爆款内容逆向工程 · Viral Deconstructor

> 把任何「想复现」的内容——爆款文案、神级 AI 回答、提示词片段，或一条短视频——逆向拆解成结构化「配方」，反推可复用的 prompt 与创作模板。核心原则：**学方法、不抄内容**。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## 这是什么

`viral-deconstructor` 是一个 [WorkBuddy](https://www.workbuddy.cn/) skill，提供两条内容逆向管线：

- **文本管线**：拆解爆款文案、标题、脚本、神级 AI 回答、别人的 prompt、Agent 行为。
- **视频管线**：抽帧 + 抽音轨 + 读元数据，拆解画面、运镜、剪辑节奏、脚本、情绪曲线。

每次拆解输出四样资产：配方报告、可复用 prompt、参数化模板、分镜脚本（视频）。

## 安装

### 方式一：git 克隆

```bash
git clone https://github.com/<你的用户名>/viral-deconstructor.git \
  ~/.workbuddy/skills/viral-deconstructor
```

### 方式二：手动放置

下载 zip 解压后，把 `viral-deconstructor` 文件夹放到：

- Windows: `C:\Users\<你>\.workbuddy\skills\`
- macOS/Linux: `~/.workbuddy/skills/`

安装后重启 WorkBuddy（或刷新技能列表），即可用自然语言触发。

## 使用

- 「帮我拆解这篇爆款小红书文案，反推可复用模板」
- 「这条视频为什么火，拆一下它的脚本和运镜节奏」
- 「分析这个 prompt 是怎么设计的，帮我复现同款风格」

## 依赖

- 文本管线：无额外依赖。
- 视频管线：需要 `ffmpeg` / `ffprobe`。

  安装：Windows `winget install Gyan.FFmpeg`；macOS `brew install ffmpeg`；Linux `apt install ffmpeg`。

## 目录结构

```
viral-deconstructor/
├── SKILL.md                    核心工作流
├── references/
│   ├── dimensions.md           拆解维度表与相似度评分
│   └── prompt_templates.md     prompt 与模板库
├── scripts/
│   └── video_prep.py           视频预处理（抽帧 + 抽音轨 + 元数据）
└── workbuddy.json              元数据
```

## License

MIT
