# AI 视频提示词库（AI Video Prompts）

本手册指导「把拆解出的分镜脚本转成 AI 视频生成工具的提示词」。适用于即梦 seedance、可灵、Sora、Runway、Pika 等主流文生/图生视频模型。拆解视频后做"复现验证"时，按本手册把分镜脚本逐镜转成提示词。

---

## 一、通用提示词结构

### 文生视频（Text-to-Video）

```
[主体] + [主体状态/动作] + [场景] + [景别] + [运镜] + [光影/氛围] + [风格] + [时长]
```

示例：

```
一位穿白衬衫的年轻女性，面对镜头表情严肃地说着什么，简洁的办公室背景，
中景，固定机位，柔和的自然光，写实电影质感，2 秒
```

### 图生视频（Image-to-Video）

基于参考图，提示词只需补充「动态 + 运镜 + 氛围」，不要重复描述图中已有的静态信息：

```
[画面中主体] 保持构图不变，[动作描述]，[运镜方向]，[氛围/光影变化]，[时长]
```

---

## 二、景别词汇（中英对照）

| 中文 | 英文 | 提示词写法 |
|---|---|---|
| 远景 | wide shot | `wide shot, full environment visible` |
| 全景 | full shot | `full body shot` |
| 中景 | medium shot | `medium shot, waist up` |
| 近景 | close-up shot | `close-up, chest up` |
| 特写 | extreme close-up | `extreme close-up, face detail` |
| 大特写 | macro detail | `macro detail shot` |

---

## 三、运镜词汇（中英对照）

| 中文 | 英文 | 提示词写法 |
|---|---|---|
| 固定机位 | static | `static camera, no movement` |
| 推镜 | push in | `slow push in` |
| 拉镜 | pull out | `slow pull out` |
| 摇镜 | pan | `pan left / pan right` |
| 移镜 | track | `tracking shot` |
| 跟拍 | follow | `follow shot, camera follows subject` |
| 升降 | crane | `crane up / crane down` |
| 环绕 | orbit | `orbit around subject` |
| 甩镜 | whip pan | `whip pan transition` |
| 变焦拉镜 | dolly zoom | `dolly zoom` |

---

## 四、风格词汇库

### 写实类
- `photorealistic`（照片级写实）
- `cinematic`（电影质感）
- `documentary style`（纪录片风格）
- `realistic, natural lighting`（写实自然光）

### 视觉风格
- `anime style`（动漫）
- `3D render, Pixar style`（3D 皮克斯风）
- `cyberpunk`（赛博朋克）
- `Chinese ink painting`（水墨国风）
- `claymation`（黏土动画）
- `low poly`（低多边形）
- `oil painting`（油画）

### 氛围质感
- `soft dreamy`（柔和梦幻）
- `moody, cinematic lighting`（情绪化电影光）
- `bright, airy`（明亮通透）
- `warm golden hour`（暖调黄金时刻）
- `cold blue tone`（冷蓝调）
- `high contrast`（高对比）

---

## 五、光影氛围词汇

| 目标 | 提示词写法 |
|---|---|
| 自然光 | `natural sunlight` |
| 逆光 | `backlit, rim light` |
| 柔光 | `soft diffused light` |
| 霓虹 | `neon lights` |
| 黄昏 | `golden hour, sunset` |
| 夜景 | `night scene, city lights` |
| 棚拍 | `studio lighting` |
| 剪影 | `silhouette` |

---

## 六、主流工具差异提示

- **即梦 seedance**：中文提示词即可，画面描述越具体越好，支持图生视频与首尾帧；多镜头叙事时逐镜生成再剪辑，不追求一镜到底。
- **可灵**：擅长写实人物与运动，图生视频强，支持运动笔刷；人物一致性用"固定参考图 + 详细外观描述"维持。
- **Sora**：长镜头与物理一致性佳，支持长时序，适合一镜到底的叙事；提示词用英文更稳。
- **Runway/Pika**：创意风格与转场强，适合实验性视觉；英文提示词，短平快。

> 通用原则：跨镜头保持角色一致时，把角色的「外貌描述 + 服装 + 发型」作为固定前缀，每镜都重复写入，避免"换镜头变脸"。

---

## 七、分镜脚本 → 提示词转换

### 转换规则

1. 分镜脚本的「画面内容」→ 提示词的「主体 + 动作 + 场景」。
2. 分镜脚本的「景别」→ 英文景别词。
3. 分镜脚本的「运镜」→ 英文运镜词。
4. 分镜脚本的「情绪/BGM」→ 光影 + 氛围词（BGM 无法由文生视频生成，需后期配音配乐）。
5. 「台词/旁白」不进画面提示词，留作后期配音文本。

### 转换示例

分镜脚本：

```
镜号 1 | 中景 | 固定 | 2s | 人物面对镜头，表情严肃 | 「你有没有发现收藏的干货从没用上」 | 紧张
```

转为提示词：

```
一位年轻女性面对镜头，表情严肃，直视观众，简洁室内背景，
medium shot，static camera，moody cinematic lighting，photorealistic，2 秒
```

### 连镜一致性模板

```
[角色]：30 岁左右女性，黑色短发，穿米色针织衫，戴细框眼镜
—— 每一镜提示词都以此开头，再叠加本镜的动作、景别、运镜
```
