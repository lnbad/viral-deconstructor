# 爆款内容逆向工程（Viral Deconstructor）

把任何「想复现」的内容——爆款文案、神级 AI 回答、提示词片段，或一条短视频——逆向拆解成结构化「配方」，反推可复用的 prompt 与创作模板。核心原则：**学方法、不抄内容**。

## 特性

- **双管线**：文本管线（文案/标题/脚本/prompt/AI 回答/Agent 行为）与视频管线（脚本 + 旁白 + 画面 + 运镜 + 剪辑节奏 + 情绪曲线）。
- **统一工作流**：判断形态 → 结构化拆解 → 产出配方 → 复现验证。
- **四样产出**：配方报告 + 可复用 prompt + 参数化模板 + 分镜脚本（视频）。
- **联动复现**：可接本地 Ollama 试跑文本配方、即梦 seedance 按分镜脚本生成视频。

## 依赖

- 文本管线：无额外依赖。
- 视频管线：需要 `ffmpeg` / `ffprobe`。安装：Windows `winget install Gyan.FFmpeg`；macOS `brew install ffmpeg`；Linux `apt install ffmpeg`。

## 使用示例

- 「帮我拆解这篇爆款小红书文案，反推可复用模板」
- 「这条视频为什么火，拆一下它的脚本和运镜节奏」
- 「分析这个 prompt 是怎么设计的，帮我复现同款风格」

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

## 许可

MIT
