# MiniMax H3 调用示例：A05 系与 B62 系，480p 至 2K（kLLM 0.2.9-rc.4.1）

MiniMax H3 的 A05 系与 B62 系，各 480p 至 2K 五档。每档一份 ComfyUI API 格式的工作流 JSON，横屏与竖屏各一份，共 20 份；下面给出以 curl 调用的完整步骤。

适用于 kLLM 0.2.9-rc.4.1 及以后的版本。B62 的 960p 与 B68（1080p、2K）需要 kLLM 0.2.9-rc.4.1：BF16 底模在单张 32 GB 显卡上的高清画布由该版本的显存自适应支持。

## A05 系

参考图与参考音频生成有声视频。480p 至 960p 为 A05，1080p 与 2K 为 A58，两者的底模与生成方式相同。

| 配方 | 功能 | 分辨率（横屏 / 竖屏） | 预计时长 | 文件 |
|---|---|---|---|---|
| A05 · 480p | 快速出片 | 864×480 / 480×864 | 约 3.5–4.5 分钟 | `a05-480p-landscape.json`、`a05-480p-portrait.json` |
| A05 · 768p | 标准画质 | 1344×768 / 768×1344 | 约 10–11 分钟 | `a05-768p-landscape.json`、`a05-768p-portrait.json` |
| A05 · 960p | 较高画质 | 1728×960 / 960×1728 | 约 16 分钟 | `a05-960p-landscape.json`、`a05-960p-portrait.json` |
| A58 · 1080p | 原生 1080p 高清 | 1920×1088 / 1088×1920 | 约 23–26 分钟 | `a58-1080p-landscape.json`、`a58-1080p-portrait.json` |
| A58 · 2K（1440p） | 原生 2K 超高清 | 2560×1440 / 1440×2560 | 约 57–61 分钟 | `a58-2k-landscape.json`、`a58-2k-portrait.json` |

## B62 系

参考图与参考音频生成有声视频，BF16 底模。480p 至 960p 为 B62，1080p 与 2K 为 B68，两者的底模与生成方式相同。

| 配方 | 功能 | 分辨率（横屏 / 竖屏） | 预计时长 | 文件 |
|---|---|---|---|---|
| B62 · 480p | 快速出片 | 864×480 / 480×864 | 约 15–18 分钟 | `b62-480p-landscape.json`、`b62-480p-portrait.json` |
| B62 · 768p | 标准画质 | 1344×768 / 768×1344 | 约 24 分钟 | `b62-768p-landscape.json`、`b62-768p-portrait.json` |
| B62 · 960p | 较高画质 | 1728×960 / 960×1728 | 约 42–44 分钟 | `b62-960p-landscape.json`、`b62-960p-portrait.json` |
| B68 · 1080p | 原生 1080p 高清 | 1920×1088 / 1088×1920 | 约 58–63 分钟 | `b68-1080p-landscape.json`、`b68-1080p-portrait.json` |
| B68 · 2K（1440p） | 原生 2K 超高清 | 2560×1440 / 1440×2560 | 约 136–146 分钟 | `b68-2k-landscape.json`、`b68-2k-portrait.json` |

预计时长为生成一段 15 秒视频的耗时，在 RTX 4080 SUPER 32 GB 上实测；同一档的横屏与竖屏像素数相同，耗时相近。视频越短，耗时越短。切换配方后的第一个作业另需约 1 分钟加载模型。

## 以 curl 调用

以下命令在 bash 中运行，只需要 curl 与系统自带的工具。示例提交 `a05-768p-portrait.json`，其他文件的调用方式相同，只换文件名。

### 1. 设定地址

在实例内调用时为本机的 ComfyUI 接口（端口 6006）；从外部调用时换成实例对外的 API 地址。

```bash
API=http://127.0.0.1:6006
```

### 2. 上传参考图与参考音频

图片与音频均以 `POST /upload/image` 上传，文件名须与 JSON 节点 259 中填写的文件名一致；`overwrite=true` 覆盖同名文件。不使用的槽位不必上传。

```bash
for f in ref_image_0.jpg ref_image_1.jpg ref_image_2.jpg ref_image_3.jpg ref_image_4.png ref_image_5.png ref_audio_0.wav ref_audio_1.wav ref_audio_2.wav; do
  curl -s -F "image=@$f" -F overwrite=true "$API/upload/image"; echo
done
```

### 3. 提交工作流

先在 JSON 的节点 259 中填写提示词（`prompt`），再以 `{"prompt": <JSON>}` 提交至 `POST /prompt`，应答中的 `prompt_id` 用于查询。将文件名换成所需的配方与方向。

```bash
F=a05-768p-portrait.json
ID=$(printf '{"prompt": %s}' "$(cat "$F")" \
  | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt" \
  | grep -o '"prompt_id": *"[^"]*"' | cut -d'"' -f4)
echo "$ID"
```

### 4. 等待完成

`GET /history/{prompt_id}` 在作业结束后给出状态：`success` 为完成，`error` 为失败（应答中有原因）。

```bash
until curl -s "$API/history/$ID" | grep -q '"status_str": *"\(success\|error\)"'; do sleep 15; done
curl -s "$API/history/$ID" | grep -o '"status_str": *"[a-z]*"'
```

### 5. 下载视频

视频的文件名在 history 应答的 `outputs` 中，以 `GET /view` 下载；同一文件也写入实例的 `/root/ComfyUI/output`。

```bash
NAME=$(curl -s "$API/history/$ID" | grep -o '"filename": *"[^"]*\.mp4"' | head -1 | cut -d'"' -f4)
curl -s -o "$NAME" "$API/view?filename=$NAME&type=output"
ls -l "$NAME"
```

### 各文件的提交命令

设定 `API` 并上传参考文件之后，任一文件均可直接提交：

```bash
printf '{"prompt": %s}' "$(cat a05-480p-landscape.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat a05-480p-portrait.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat a05-768p-landscape.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat a05-768p-portrait.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat a05-960p-landscape.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat a05-960p-portrait.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat a58-1080p-landscape.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat a58-1080p-portrait.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat a58-2k-landscape.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat a58-2k-portrait.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat b62-480p-landscape.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat b62-480p-portrait.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat b62-768p-landscape.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat b62-768p-portrait.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat b62-960p-landscape.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat b62-960p-portrait.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat b68-1080p-landscape.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat b68-1080p-portrait.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat b68-2k-landscape.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
printf '{"prompt": %s}' "$(cat b68-2k-portrait.json)" | curl -s -H 'Content-Type: application/json' -d @- "$API/prompt"; echo
```

## 输入说明

- 必填项：提示词（`prompt`，任意非空文本）与第一张参考图（`ref_image_0`）。
- 时长（`seconds`）：1 至 15 秒的整数。所请求的时长向上取整到模型的帧间隔：1 秒输出 39 帧（约 1.6 秒），5 秒输出 124 帧（约 5.2 秒），15 秒输出 362 帧（约 15.1 秒）。
- 参考槽位：A05 的文件为 `ref_image_0` 至 `ref_image_5`，A58、B62、B68 的文件为 `ref_image_0` 至 `ref_image_8`，均有 `ref_audio_0` 至 `ref_audio_2`。图片与音频之间没有配对要求，可任意组合，例如 2 张图片与 3 段音频。
- 不使用的槽位：保留键名，值填空字符串 `""`。不要删除节点 259 的键或节点 303 的连线，否则请求不被识别。空槽位以空白图片或空白音频参与生成，因此提示词中的 `<Picture n>` 与 `<Audio n>` 始终对应第 n 个槽位（`ref_image_{n-1}`、`ref_audio_{n-1}`）。
- 随机种子：节点 63 的 `noise_seed`。分辨率由节点 259 的 `aspect_ratio` 与 `megapixels` 决定，每个文件已按其档位填好，不修改。
