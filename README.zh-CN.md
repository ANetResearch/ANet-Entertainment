<div align="center">

<img src="assets/logos/anet-smiley.png" width="88" alt="ANET" />

# ANET Entertainment

**围绕 [Agent Network](https://agentnetwork.org.cn/) 的 AI 科幻影像，连同做出它的全部材料一起公开：<br/>每一条提示词、每一个种子、每一条素材，以及决定怎么拍的那些实验。**

[**在线观看**](https://anetresearch.github.io/ANet-Entertainment/) · [**实验室**](https://anetresearch.github.io/ANet-Entertainment/lab/) · [**成片发布**](https://github.com/ANetResearch/ANet-Entertainment/releases) · [**自己拍一条**](docs/pipeline.md) · [**English**](README.md)

<a href="https://anetresearch.github.io/ANet-Entertainment/"><img src="assets/readme/site-home.jpg" alt="ANET Entertainment 站点首页：短片《未熄》" /></a>

</div>

## 这是什么

一个放在仓库里的片场。目前有三部作品、621 个镜头，全部用 [AutoDL](https://www.autodl.art/) 上的 MiniMax H3 生成，分镜图由 gpt-image 绘制。影片是《流浪地球》世界观下的同人番外，人物与情节均为原创。

它们讲的是同一件事：所有人只对着一个中心说话，中心一沉默，失去的不只是中心，而是彼此。[Agent Network](https://agentnetwork.org.cn/)（ANET）是一层薄协议，让人和机器不经过任何中心也能认出对方、分工、留下回执。

本仓库同时发布 ANet Research 的视频生成推理引擎 **kLLM** 的公开样例，见 [kLLM 样例](#kllm-样例)。

## 观看

| | 片名 | 类型 | 时长 | 镜头 | 在线看 | 下载 |
|---|---|---|---|---|---|---|
| <img src="site/public/media/weixi/poster.jpg" width="150" alt="" /> | **未熄** | 短片，2.39:1，旁白、配乐、中文字幕 | 12:14 | 82 | [播放](https://anetresearch.github.io/ANet-Entertainment/watch/weixi/) | [`weixi-v3`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/weixi-v3) |
| <img src="site/public/media/series/poster.jpg" width="150" alt="" /> | **未熄之网** | 剧集，12 集，伪纪录片体 | 77 分钟 | 497 | [播放](https://anetresearch.github.io/ANet-Entertainment/watch/series/) | [`series-v1`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/series-v1) |
| <img src="site/public/media/xinghuo/poster.jpg" width="150" alt="" /> | **星火燎银河** | 连续短剧，剧本 60 集，已出片 2 集，16:9，同人作品 | 7 分钟 | 33 | [播放](https://anetresearch.github.io/ANet-Entertainment/watch/xinghuo/) · [剧本](https://anetresearch.github.io/ANet-Entertainment/script/xinghuo/) | [`xinghuo-v1`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/xinghuo-v1) |
| <img src="site/public/media/sp01/poster.jpg" width="150" alt="" /> | **第一页** | 番外，粗剪 | 6:06 | 42 | [播放](https://anetresearch.github.io/ANet-Entertainment/watch/sp01/) | [`episodes/sp01`](episodes/sp01) |

《未熄》附 `.srt` 字幕，并内封一条字幕轨；剧集第 5 到 12 集的 `.srt` 在发布页。

### 剧集分集

| 集 | 标题 | 科普概念 | 集 | 标题 | 科普概念 |
|---|---|---|---|---|---|
| 01 | 孤岛 | 中心化单点信任、围墙花园 | 07 | 二点六 | 廉价异构网络对强同质模型 |
| 02 | 自证 | 自证明身份 | 08 | 木星 | 单点失效 |
| 03 | 发现 | agent:// 能力发现 | 09 | 微光 | 共享认知平面 |
| 04 | 委派 | 任务委派与协作 | 10 | 饱和 | 大规模协作与贡献署名 |
| 05 | 回执 | 密码学可验证回执 | 11 | 点燃 | 跨域协作与结算 |
| 06 | 窄腰 | 轻薄协议层、异构互联 | 12 | 属于所有人 | 开放治理 |

人物：阿牧（主角，通信维护工程师）、波爷（老协议工程师，导师）、小满（学徒）、金老板（地表车队老板）、邢总督（地下城总督）、周研究员（苏拉威西转向发动机驻站研究员）、“螺丝”（ANET 的第一个节点，一台旧维修机器人）、MOSS（红色镜头）。

## 实验室：同一份输入，两个工作流

《未熄》的画面看着发糊。为了找原因，我们挑了 6 个有人物、有动作的镜头，把请求原样再提交一次（提示词、种子、时长、分辨率、参考图逐字节相同），只换成同一平台上的另一个 H3 工作流。

<a href="https://anetresearch.github.io/ANet-Entertainment/lab/"><img src="assets/readme/lab-sharpness.jpg" alt="镜头 s05 的 100% 裁切：左为 INT8 工作流，右为升级画质工作流" /></a>

| 镜头 | 清晰度（拉普拉斯方差） | 变化 | 视频码率 kb/s |
|---|---|---|---|
| s05 | 293 → **412** | +41% | 7,852 → 7,511 |
| s41 | 93 → **255** | +175% | 7,971 → 11,577 |
| s51 | 64 → **132** | +105% | 7,988 → 9,167 |
| s56 | 40 → **53** | +33% | 7,998 → 9,623 |
| s68 | 94 → **98** | +5% | 7,985 → 11,986 |
| s80 | 229 → **347** | +51% | 7,570 → 7,448 |

箭头左边是拍片所用的 H3 INT8 工作流，右边是升级画质的 H3 工作流。两边输出都是 1344×768、24 帧，价格同为 ¥0.05/秒，所以糊不是分辨率的问题。

这组结果说明不了的事：每个镜头只有一条，是抽样不是统计；同一个种子在两个工作流上不会出同一个画面，s41 和 s68 的调度也不一样；大幅运动的两个镜头（s56、s68）提升最小。

**[打开交互对比页](https://anetresearch.github.io/ANet-Entertainment/lab/)**：同步并排播放、像素放大镜、滑动对比。原始片段、请求记录和测量脚本在 [`lab/`](lab)。

## 自己拍一条

整条流水线在 [`tools/`](tools)。需要 Python 3.10 以上（`requests`、`Pillow`），剪辑需要 `ffmpeg`，另需 AutoDL 的 API 令牌和一个图像模型的密钥。

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/ANetResearch/ANet-Entertainment
cd ANet-Entertainment && git sparse-checkout set tools series refs assets
cp tools/config.example.json tools/config.json      # 填入自己的密钥；该文件不进 Git

python tools/pipeline.py frames 1 --only s01         # 画第 1 集镜头 s01 的分镜图
python tools/pipeline.py videos 1 --only s01 --dry   # 只打印将要提交的提示词和输入图，不花钱
python tools/pipeline.py videos 1 --only s01         # 开拍：分镜图加 1 到 4 张随机参考图
python tools/pipeline.py status                      # 已花费金额与 config.json 里的预算
```

请用上面的稀疏克隆：完整仓库带着约 13 GB 的片段。脚本、分镜、多条素材、试听、剪辑、旁白和循环配乐的做法见 [`docs/pipeline.md`](docs/pipeline.md)。

## 仓库结构

| 路径 | 内容 |
|---|---|
| [`site/`](site) | 网站（React、Tailwind、shadcn/ui）。上新片只需在 [`site/src/data/catalog.ts`](site/src/data/catalog.ts) 加一条 |
| [`series/`](series) | 系列设定与每部作品的分镜脚本：镜头时长、分镜图提示词、动作、对白、旁白 |
| [`episodes/`](episodes) | 每部作品的选用片段（`clips/`）、备选条（`alt/`）、分镜图、实际提交的提示词、试听结果 |
| [`film/`](film) | 《未熄》的创作说明、镜头设计、剪辑表、配乐编排、旁白音频 |
| [`music/`](music) | 8 个配乐主题的原始音轨与 12 秒无缝循环 |
| [`refs/`](refs) | 人物、场景、道具参考图与索引 |
| [`lab/`](lab) | 实验，第一项即上面的工作流对比 |
| [`tools/`](tools) | 生成、检查与剪辑流水线 |
| [`kllm/`](kllm) | kLLM 对照页面生成器与 A05 系列配方 |
| [`docs/`](docs) | 指南 |

## kLLM 样例

kLLM 是 ANet Research 研发的大模型推理引擎，以单个可执行程序交付，直接读取模型发布方的原始权重运行，兼容 ComfyUI 工作流接口。在视频生成方向，它在单张 RTX 4080 SUPER 等显卡上运行 MiniMax H3 参考生成视频。本仓库发布其样例，每条附实测耗时与显存峰值。

| 位置 | 内容 |
|---|---|
| 发布 [`kllm-samples`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/kllm-samples) | 既有测试报告中的样例，原样文件，含仅供对照的第三方输出 |
| 发布 [`kllm-rc4-runs`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/kllm-rc4-runs) | 0.2.9-rc.4 开发构建的全部实测出片，随测试持续追加 |
| 发布 [`kllm-rc4-full`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/kllm-rc4-full) | 0.2.9-rc.4 在单张 32 GB 显卡上经 ComfyUI 接口的全系列实测 |
| [对照页面](https://anetresearch.github.io/ANet-Entertainment/kllm/) | 按方案以关键帧对照样例，并可同步播放；内容已加密，需访问密钥 |
| [`kllm/README.md`](kllm/README.md) | 对照页面、发布与下载校验 |

## 本站使用

- 图表与表格：[Lieflat Charts](https://github.com/larashero3-dotcom/lieflat-charts)，Mono 色板，模板 F5、F6、F12
- 动效：[transitions.dev](https://github.com/Jakubantalik/transitions.dev) 的配方与动效变量
- 图标：[morphicons](https://github.com/guillermolg00/morphicons)，图标数据来自 Lucide
- 组件：[shadcn/ui](https://ui.shadcn.com)（Base UI）

许可与署名见 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。

## 参与

欢迎提 issue 和 PR：更好的剪辑、字幕修正、翻译、新的实验。凡是要花生成预算的事，请先开 issue。

## 声明

本作品为同人性质的番外创作，人物与情节均为原创，不代表《流浪地球》官方。
