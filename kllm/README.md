# kLLM 样例

kLLM 是 ANet Research 研发的大模型推理引擎，以单个可执行程序交付，直接读取模型发布方的原始权重运行，兼容 ComfyUI 工作流接口与统一的视频生成请求。在视频生成方向，kLLM 在单张 RTX 4080 SUPER 等显卡上运行 MiniMax H3 参考生成视频，并按方案编号提供多种画质与速度的组合。本仓库发布其视频生成样例。

本目录收录对照页面的生成器与 MiniMax H3 工作流配方。视频文件存放在本仓库的发布页面，不进入 Git 历史；样例的说明与实测数据只在加密的对照页面中提供。

| 路径 | 内容 |
|---|---|
| [`tools/build_page.py`](tools/build_page.py) | 对照页面生成器：把样例数据用访问密钥加密后写入页面 |
| [`tools/page.html`](tools/page.html) | 对照页面模板：输入访问密钥后在浏览器内解密；以关键帧矩阵并列显示每个对比方案的样例，提供逐帧对照、同步播放、按系列浏览与可排序的明细表，并把样例视频依次缓存到本浏览器 |
| [`tools/sw.js`](tools/sw.js) | 对照页面的 Service Worker：已缓存的样例视频与关键帧从本机缓存读取，未缓存的照常在线加载 |
| [`workflows/`](workflows/) | MiniMax H3 工作流配方，按系列列出（现有 A05 系列：480p、768p、960p、1080p、2K）：ComfyUI API 格式 JSON（横屏与竖屏各一份）、README 与 ZIP，页面列出功能、分辨率与预计时长，发布于 <https://anetresearch.github.io/ANet-Entertainment/kllm/workflows/> |

## 发布

| 发布 | 内容 |
|---|---|
| [`kllm-samples`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/kllm-samples) | 既有测试报告中的样例，原样文件；其中第三方接口（MiniMax 官方 API 等）的输出由第三方生成，仅供对照 |
| [`kllm-rc4-runs`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/kllm-rc4-runs) | 0.2.9-rc.4 开发构建的全部实测出片，持续追加 |
| [`kllm-rc4-full`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/kllm-rc4-full) | 0.2.9-rc.4 在单张 32 GB 显卡上经 ComfyUI 接口的全系列实测，持续追加 |

后续版本的实测出片以新的发布追加。

## 校验

各文件的 SHA-256 摘要显示在发布页面的文件列表中。下载后可按摘要校验，例如：

```sh
sha256sum rc4-a59-portrait-s42-01.mp4
```

## 对照页面

页面地址为 <https://anetresearch.github.io/ANet-Entertainment/kllm/>，需访问密钥（站点首页为 ANET Entertainment 片库，对照页面在其 `/kllm/` 路径下）。页面中的全部对照数据（样例列表、视频地址、实测数据与说明）以 PBKDF2-SHA256（600,000 次迭代）派生的密钥经 AES-256-GCM 加密，浏览器在输入密钥后用 WebCrypto 解密；未输入密钥时页面只显示密钥输入框。密钥可选择记在本浏览器中，并可随时清除。

页面分为四个视图。“对比方案”左侧列出全部方案，右侧以关键帧矩阵并列显示所选方案的样例：每行一个样例，每列一个时刻。点击任一画面进入逐帧对照，各样例在同一时刻的画面并列放大，并可切换为视频在该时刻、按原始分辨率解码的画面；“同步播放视频”同时播放本方案的视频，进度与拖动保持同步。“浏览样例”按系列与编号列出全部样例，画面随指针逐帧预览；“全部数据”为可排序的明细表；在这两处选中的样例（最多 4 个）在“自选对比”中以同样的方式对照。

关键帧：每个样例在时长的 (i + 0.5) / 6 处（i = 0 至 5）各取一帧，长边缩放到 480 像素，6 帧横向拼成一张 WebP 图，发布在 gh-pages 分支的 `kllm/kf/<样例文件名>.webp`。浏览过的关键帧由 Service Worker 缓存在本浏览器。关键帧用于快速对照构图与动作，比较清晰度以原始画面或视频为准。

解锁后，页面把全部样例视频排入载入队列，依次下载到本浏览器的 Cache Storage，并在页面顶部显示已缓存的个数与容量、下载速率与预计剩余时间；正在查看的对比方案中的样例优先下载。Service Worker 从本机缓存回放已缓存的视频，再次打开页面时不再重新下载。队列可暂停与继续，缓存可随时清除；同一浏览器打开多个标签页时，只有一个标签页负责下载。

视频发布地址不提供跨域访问头，缓存副本为不透明响应：进度按已完成的文件计算，速率为最近完成文件的平均值。无法播放的副本被删除，该视频改为在线加载。缓存受浏览器存储配额约束，页面会申请持久保存，未获准时浏览器可能在存储紧张时清理缓存。浏览器处于无痕模式或不支持 Service Worker 时，视频照常在线播放。

生成页面（样例数据不公开）：

```sh
python3 kllm/tools/build_page.py --manifest <样例清单> --comparisons <对比记录> \
    --keyframes <关键帧索引> --key-file <访问密钥文件> --out <输出目录>/index.html
```

生成器同时把 `sw.js` 写到页面所在目录，两个文件须一同发布到 `/kllm/`，关键帧发布到 `/kllm/kf/`。生成器需要 Python 3.8 及以上版本与 `cryptography` 包。
