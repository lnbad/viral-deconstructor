# 安装与使用说明（多平台）

`viral-deconstructor` 的核心方法论（`references/` 目录，5 万多字）是**纯 Markdown + Python 脚本**，平台无关。不同 Agent 平台的差异只在「入口层」——本文件告诉你各平台分别怎么装、怎么触发。

---

## 目录结构速览

```
viral-deconstructor/
├── SKILL.md                 # 入口（遵循 Anthropic Agent Skills 开放标准）
├── workbuddy.json           # WorkBuddy 附加元数据（其他平台可忽略）
├── universal.md             # ★ 跨平台超级提示词（任何 AI 粘贴即用）
├── INSTALL.md               # 本文件
├── README.md                # 项目总说明
├── LICENSE                  # MIT
├── references/              # ★ 核心知识库（通用，5 万字方法论）
│   ├── dimensions.md        # 拆解维度表 + 相似度评分
│   ├── text-playbook.md     # 文本专项：钩子/结构/人设/节奏/情绪/CTA/标题
│   ├── video-playbook.md    # 视频专项：景别/构图/运镜/剪辑/分镜
│   ├── ai-video-prompts.md  # AI 视频提示词库
│   ├── video-role-swap.md   # 视频一比一换角色复刻
│   ├── prompt-reverse-engineering.md  # 提示词逆向方法论
│   ├── platforms.md         # 6 大平台总纲
│   ├── platforms/           # 6 大平台各自深度手册
│   ├── genres.md            # 垂类：带货/口播/剧情/科普/情感/职场
│   ├── case-studies.md      # 真实爆款拆解示范
│   ├── verification.md      # 复现验证 + A/B
│   └── pitfalls.md          # 误区 + 版权红线 + FAQ
├── scripts/
│   └── video_prep.py        # 视频预处理（抽帧/抽音轨/元数据）
└── platform-adapters/       # ★ 各平台适配文件
    ├── cursor.md            # Cursor 规则文件（.cursorrules）
    └── coze-dify.md         # Coze / Dify 工作流拆解方案
```

---

## 各平台安装方式

### 1. WorkBuddy（原生支持）

```bash
# 复制到用户级技能目录
cp -r viral-deconstructor ~/.workbuddy/skills/
```

重启 WorkBuddy 或在技能列表刷新后，用自然语言触发，例如：

> 帮我拆解这篇爆款文案 / 这条视频

### 2. Claude Code / Claude Desktop（原生兼容）

本项目的 `SKILL.md` 用的就是 Anthropic Agent Skills 标准，直接整目录复制即可，无需任何改动：

```bash
# Claude Code
mkdir -p ~/.claude/skills
cp -r viral-deconstructor ~/.claude/skills/

# 或项目级（仅当前项目生效）
cp -r viral-deconstructor ./.claude/skills/
```

触发词同上，`description` 字段会自动匹配。

### 3. Cursor（规则文件适配）

Cursor 使用 `.cursorrules` 或 `.cursor/rules/*.mdc` 规则文件。把 `platform-adapters/cursor.md` 的内容复制到项目根目录的 `.cursorrules` 即可：

```bash
cp viral-deconstructor/platform-adapters/cursor.md ./.cursorrules
```

> Cursor 是"项目规则"而非"技能库"机制，`references/` 里的手册建议作为项目文档或注释让 AI 按需读取。

### 4. Kimi / 通义 / 文心 / 豆包（常用语 / 智能体适配）

这类平台支持「常用语」「智能体人设」或「知识库」：

- **最简**：直接粘贴 `universal.md` 里的【超级提示词】当人设/常用语。
- **更强**：把 `references/` 目录上传为该平台的「知识库 / 文档库」，再用超级提示词开场，让它按手册拆解。

### 5. Coze / Dify（工作流平台适配）

这类平台不是"对话即用"，需要拆成「知识库 + 工作流」。完整拆解方案见 `platform-adapters/coze-dify.md`，要点：

1. 把 `references/` 上传为**知识库**；
2. 把六步工作流做成**工作流节点**（形态判断 → 分流 → 拆解 → 产出 → 验证 → 报告）；
3. 用变量节点串联，输出配方报告。

### 6. ChatGPT / Gemini（纯对话平台适配）

无技能机制，直接用 `universal.md`：

- **单次用**：粘贴【超级提示词】+ 你的内容；
- **反复用**：把超级提示词设进 Custom Instructions（ChatGPT）或 System Prompt（Gemini/API）。

---

## 视频管线的额外依赖

视频管线需要 `ffmpeg`（抽帧、抽音轨）和 `scripts/video_prep.py`：

```bash
# Windows
winget install Gyan.FFmpeg

# macOS
brew install ffmpeg

# Linux
sudo apt install ffmpeg
```

文本管线零依赖，任何平台都能立刻用。

---

## 各平台适配成本速查

| 平台 | 入口 | 成本 | 触发方式 |
|---|---|---|---|
| WorkBuddy | SKILL.md | 零 | 自然语言 |
| Claude Code / Desktop | SKILL.md | 零 | 自然语言 |
| Cursor | .cursorrules | 低 | 项目规则 |
| Kimi / 通义 / 豆包 | 常用语 / 智能体 | 低 | 超级提示词 |
| ChatGPT / Gemini | Custom Instructions | 低 | 超级提示词 |
| Coze / Dify | 知识库 + 工作流 | 中 | 工作流节点 |
