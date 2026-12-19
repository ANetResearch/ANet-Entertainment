# ANet 品牌配色

版本 v1.2 · 2026-12-19 · 适用于 Agent Network、ANet Research、kLLM、TokenHub、TokenBox

v1.2 新增第 4 节 ANet Prime 界面配色，供面向政府与企业的产品使用；TokenHub 改用该配色。

本文件汇总 ANet 各品牌的标准色值。标志用色与界面用色分开管理：标志只使用“标志色”，网站与产品界面使用各自的“界面配色”。

## 1. 标志色

用于全部标志、字标与图形标。不得用于界面状态（成功、警告、错误等）。

| 名称 | HEX | RGB | 用途 |
| --- | --- | --- | --- |
| 标志红 | `#E93024` | 233, 48, 36 | 徽标外框、字标后段（kLLM 的 LLM，TokenHub 的 Hub，TokenBox 的 Box）、笑脸的外框与节点 |
| 标志黑 | `#000000` | 0, 0, 0 | 徽标底板、笑脸深色脸 |
| 标志白 | `#FFFFFF` | 255, 255, 255 | 深底上的徽标文字、笑脸浅色脸 |
| 字标墨色 | `#1A1C1F` | 26, 28, 31 | 浅底版字标的前段（k、Token） |
| 字标浅色 | `#F9FAFB` | 249, 250, 251 | 深底版字标的前段 |

说明：Agent Network 与 ANet Research 徽标的字母中含 `#EE342E`、`#ED2D28`，与标志红视为同一颜色；新制作的物料一律使用 `#E93024`。

## 2. Agent Network 界面配色

用于 agentnetwork.org.cn 及 Agent Network 相关的网页、文档与演示材料。TokenBox 在确定独立界面配色之前沿用本组；TokenHub 使用第 4 节 ANet Prime。

| 名称 | HEX | RGB | 用途 |
| --- | --- | --- | --- |
| 品牌红 | `#E60000` | 230, 0, 0 | 主要按钮、链接、强调 |
| 品牌红（悬停） | `#CC0000` | 204, 0, 0 | 按钮与链接的悬停、按下状态 |
| 近黑 | `#0D0D0F` | 13, 13, 15 | 正文、深色背景 |
| 深色卡片 | `#101216` | 16, 18, 22 | 深色背景上的卡片 |
| 浅灰背景 | `#F7F8FB` | 247, 248, 251 | 浅色页面背景 |
| 白 | `#FFFFFF` | 255, 255, 255 | 卡片、浅色表面 |
| 次级文字 | `#3A3F47` | 58, 63, 71 | 次要正文 |
| 三级文字 | `#5F646B` | 95, 100, 107 | 说明、注释 |
| 分隔线 | `#E7EAEE` | 231, 234, 238 | 浅色背景上的边框与分隔线 |
| 深色分隔线 | `#23262D` | 35, 38, 45 | 深色背景上的边框与分隔线 |
| 辅助蓝紫 | `#5B6CFF` | 91, 108, 255 | 少量辅助强调，仅用于文字 |
| 辅助青绿 | `#12A594` | 18, 165, 148 | 少量辅助强调，仅用于文字 |

```css
:root {
  --anet-red: #E60000;
  --anet-red-hover: #CC0000;
  --anet-ink: #0D0D0F;
  --anet-card-dark: #101216;
  --anet-bg: #F7F8FB;
  --anet-white: #FFFFFF;
  --anet-text-2: #3A3F47;
  --anet-text-3: #5F646B;
  --anet-line: #E7EAEE;
  --anet-line-dark: #23262D;
  --anet-indigo: #5B6CFF;
  --anet-teal: #12A594;
  --anet-logo-red: #E93024;
}
```

## 3. kLLM 界面配色

用于 kllm.agentnetwork.org.cn、kLLM 文档与 kLLM 产品界面。以中性灰阶为主，红色只用于标志与插图的“缝”。

### 核心色

| 名称 | 浅色主题 | 深色主题 | 用途 |
| --- | --- | --- | --- |
| Paper | `#F0EFEB` | `#1C1C1A` | 页面背景 |
| Ink | `#1C1C1A` | `#F0EFEB` | 正文、主要操作 |
| Signal | `#34519A` | `#9DB1E4` | 焦点环与链接悬停，仅此两处 |
| Seam | `#E93024` | `#E93024` | 字标的 LLM、标志与插图中的缝，不作状态色 |
| Destructive | `#A8261D` | — | 删除等破坏性操作 |

### 灰阶（L1–L7）

| 级 | 浅色主题 | 深色主题 | 用途 |
| --- | --- | --- | --- |
| L1 | `#1C1C1A` | `#F0EFEB` | 墨色 |
| L2 | `#4A4944` | `#DCDAD2` | |
| L3 | `#6A6963` | `#C9C7BD` | |
| L4 | `#8F8E88` | `#B3B0A4` | 弱化文字 |
| L5 | `#B0AFA9` | `#8F8E88` | |
| L6 | `#C6C5BF` | `#6A6963` | 淡色 |
| L7 | `#D8D7D1` | `#4A4944` | |

浅色主题中需满足 WCAG AA 的弱化文字使用 `#5F5E58`，深色主题使用 `#AEABA0`。

```css
:root {
  --kllm-paper: #F0EFEB;
  --kllm-ink: #1C1C1A;
  --kllm-signal: #34519A;
  --kllm-seam: #E93024;
  --kllm-destructive: #A8261D;
  --kllm-l1: #1C1C1A; --kllm-l2: #4A4944; --kllm-l3: #6A6963; --kllm-l4: #8F8E88;
  --kllm-l5: #B0AFA9; --kllm-l6: #C6C5BF; --kllm-l7: #D8D7D1;
  --kllm-text-muted: #5F5E58;
}
```

## 4. ANet Prime 界面配色

用于面向政府与企业的产品界面：TokenHub 控制台与客户端、ANet One 企业版、交付设备的本地管理界面，以及面向政企客户的演示材料。设计取向为安静、精确、有秩序：中性灰阶承担几乎全部视觉表达，红色只作为信号出现。浅色主题由 kLLM 的 Paper 与 Ink 演进而来，深色主题为石墨灰阶。

### 核心色

| 名称 | 浅色主题 | 深色主题 | 用途 |
| --- | --- | --- | --- |
| Canvas | `#F0EFEB` | `#121211` | 页面背景 |
| Surface | `#FAFAF8` | `#1A1A19` | 卡片、表格、输入框 |
| Layer | `#E8E6E1` | `#262624` | 悬停、导航选中背景、代码块 |
| Line | `#D8D6D0` | `#2E2E2C` | 分隔线、表格线 |
| Line Strong | `#BDBBB4` | `#454542` | 输入框与次要按钮的边框 |
| Ink | `#1C1C1A` | `#EEEEEC` | 正文；主要按钮底色（深色主题反转） |
| Text 2 | `#4A4944` | `#B5B4AE` | 次要正文 |
| Text 3 | `#64625C` | `#8E8D87` | 说明、表头、时间戳 |
| Disabled | `#8F8D87` | `#5F5E5A` | 禁用状态与占位文字，不承载必要信息 |
| Prime Red | `#AC3932` | `#D2483F` | 信号：导航选中圆点、运行状态圆点、关键数据 |

Text 3 及以上的文字色在 Canvas、Surface 与 Layer 上均满足 WCAG AA（对比度不低于 4.5:1）。Prime Red 在全部背景上不低于 3:1，用于图形与大号数字，不用于正文和小号文字。

### 状态色

状态色只表示状态，必须与图标和文字标签同时出现，不单独以颜色传达含义。

| 名称 | 浅色主题 | 深色主题 | 用途 |
| --- | --- | --- | --- |
| Success | `#2E6B4E` | `#6DBE8F` | 正常、已完成 |
| Warning | `#8A5A00` | `#D6A23E` | 需要关注 |
| Critical | `#9E1F45` | `#E8698A` | 高危、失败、破坏性操作 |
| Info | `#3D4F73` | `#9DB1E4` | 提示信息 |

Critical 与 Prime Red 色相不同，二者不在同一组件中同时使用。

### 使用比例与组件

中性色约占界面面积的 98%，Prime Red 不超过约 2%。红色是信号，不是背景。

| 元素 | 规则 |
| --- | --- |
| 主要按钮 | Ink 底、Surface 文字；深色主题反转 |
| 次要按钮 | Surface 底、Line Strong 边框、Ink 文字 |
| 破坏性操作 | Critical 文字与边框，配图标，并要求二次确认 |
| 导航选中 | Layer 背景，加 6 px Prime Red 圆点 |
| 运行状态 | Prime Red 圆点，可使用平缓的明暗变化 |
| 输入框 | Line Strong 边框；聚焦时显示 2 px Ink 焦点环，外偏移 2 px |
| 图表 | 灰阶为主，关键数据或当前选中项使用 Prime Red；多系列分类色另行规定 |
| 圆角 | 6 px（控件）至 8 px（卡片） |
| 阴影 | 仅菜单、对话框等浮层使用一层轻阴影 |
| 渐变与发光 | 不使用 |
| 标志 | 标志红 `#E93024` 与条带字形只出现在标志中，不延伸到产品标题与按钮 |

### 字体

西文使用 Inter，中文使用思源黑体（Noto Sans CJK SC），与 ANet One 一致；数值、Token 计数与日志使用等宽字体 JetBrains Mono，表格中的数字使用等宽数字（`font-variant-numeric: tabular-nums`）。

```css
:root {
  --prime-canvas: #F0EFEB;
  --prime-surface: #FAFAF8;
  --prime-layer: #E8E6E1;
  --prime-line: #D8D6D0;
  --prime-line-strong: #BDBBB4;
  --prime-ink: #1C1C1A;
  --prime-text-2: #4A4944;
  --prime-text-3: #64625C;
  --prime-disabled: #8F8D87;
  --prime-red: #AC3932;
  --prime-success: #2E6B4E;
  --prime-warning: #8A5A00;
  --prime-critical: #9E1F45;
  --prime-info: #3D4F73;
}
[data-theme="dark"] {
  --prime-canvas: #121211;
  --prime-surface: #1A1A19;
  --prime-layer: #262624;
  --prime-line: #2E2E2C;
  --prime-line-strong: #454542;
  --prime-ink: #EEEEEC;
  --prime-text-2: #B5B4AE;
  --prime-text-3: #8E8D87;
  --prime-disabled: #5F5E5A;
  --prime-red: #D2483F;
  --prime-success: #6DBE8F;
  --prime-warning: #D6A23E;
  --prime-critical: #E8698A;
  --prime-info: #9DB1E4;
}
```

## 5. TokenHub 与 TokenBox

- 字标：前段（Token）浅底用 `#1A1C1F`、深底用 `#F9FAFB`；后段（Hub、Box）用标志红 `#E93024`。
- 界面：TokenHub 使用第 4 节 ANet Prime；TokenBox 在确定独立配色之前沿用第 2 节 Agent Network 界面配色。

## 6. 使用规则

1. 标志红 `#E93024` 只用于标志、字标、图形标与插图；界面强调色使用各自界面配色中的颜色。
2. 不在标志中使用界面品牌红 `#E60000`，也不调整标志红的明度或饱和度。
3. 标志红、品牌红与 Prime Red 不作为成功、警告、错误等状态色；ANet Prime 的 Critical 是独立的状态色，须与图标和文字标签同时使用。
4. 浅色背景使用浅底版标志，深色背景使用深底版标志。
5. 文字颜色使用表中的墨色与灰阶，不使用标志红排正文。
