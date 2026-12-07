<div align="center">

<img src="assets/logos/anet-smiley.png" width="88" alt="ANET" />

# ANET Entertainment

**AI-made science fiction about [Agent Network](https://agentnetwork.org.cn/), published with everything it took to make it:<br/>every prompt, every seed, every take, and the experiments that decided how to shoot.**

[![Watch online](https://img.shields.io/badge/watch-online-1C1C1A?style=flat-square)](https://anetresearch.github.io/ANet-Entertainment/)
[![Releases](https://img.shields.io/github/v/release/ANetResearch/ANet-Entertainment?style=flat-square&label=latest%20cut&color=1C1C1A)](https://github.com/ANetResearch/ANet-Entertainment/releases)
[![Stars](https://img.shields.io/github/stars/ANetResearch/ANet-Entertainment?style=flat-square&color=1C1C1A)](https://github.com/ANetResearch/ANet-Entertainment/stargazers)

[**Watch**](https://anetresearch.github.io/ANet-Entertainment/) · [**Lab**](https://anetresearch.github.io/ANet-Entertainment/lab/) · [**Releases**](https://github.com/ANetResearch/ANet-Entertainment/releases) · [**Make your own**](docs/pipeline.md) · [**简体中文**](README.zh-CN.md)

<a href="https://anetresearch.github.io/ANet-Entertainment/"><img src="assets/readme/site-home.jpg" alt="The ANET Entertainment site: the short film 未熄 on the home page" /></a>

</div>

## What is this?

A studio in a repository. Three titles so far, 621 shots, all generated with MiniMax H3 on [AutoDL](https://www.autodl.art/) from storyboards drawn by gpt-image. The films are fan-made side stories set in the world of *The Wandering Earth*; the characters and plots are original.

They all tell one story: when everyone talks only to one centre and the centre goes silent, people lose each other, not just the centre. [Agent Network](https://agentnetwork.org.cn/) (ANET) is a thin protocol that lets people and machines recognise each other, split work and keep receipts without any centre.

The repository also hosts the public samples of **kLLM**, ANet Research's inference engine for video generation. See [kLLM samples](#kllm-samples).

## Watch

| | Title | Kind | Length | Shots | Watch | Download |
|---|---|---|---|---|---|---|
| <img src="site/public/media/weixi/poster.jpg" width="150" alt="" /> | **未熄** *Unextinguished* | Short film, 2.39:1, narration, score, Chinese subtitles | 12:14 | 82 | [Play](https://anetresearch.github.io/ANet-Entertainment/watch/weixi/) | [`weixi-v3`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/weixi-v3) |
| <img src="site/public/media/series/poster.jpg" width="150" alt="" /> | **未熄之网** *The Net That Stayed Lit* | Series, 12 episodes, mockumentary | 77 min | 497 | [Play](https://anetresearch.github.io/ANet-Entertainment/watch/series/) | [`series-v1`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/series-v1) |
| <img src="site/public/media/xinghuo/poster.jpg" width="150" alt="" /> | **星火燎银河** *A Spark Across the Galaxy* | Serial, 60 episodes scripted, 2 filmed (1080p, storyboard-first), 16:9, fan work | 7 min | 94 | [Play](https://anetresearch.github.io/ANet-Entertainment/watch/xinghuo/) · [Script](https://anetresearch.github.io/ANet-Entertainment/script/xinghuo/) | [`xinghuo-v1`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/xinghuo-v1) |
| <img src="site/public/media/sp01/poster.jpg" width="150" alt="" /> | **第一页** *Page One* | Special, rough cut | 6:06 | 42 | [Play](https://anetresearch.github.io/ANet-Entertainment/watch/sp01/) | [`episodes/sp01`](episodes/sp01) |
| <img src="site/public/media/we3/poster.jpg" width="150" alt="" /> | **流浪地球3 · ANet 版** *The Wandering Earth III — ANet Pilot* | Pilot screenplay and storyboard (concept, not filmed), 16:9 | 35:36 | 309 | [Storyboard](https://anetresearch.github.io/ANet-Entertainment/script/we3/) · [Script](series/we3/剧本.md) | — |

The dialogue is in Mandarin. *未熄* ships with an `.srt` and an embedded subtitle track; episodes 5 to 12 of the series have `.srt` files in the release.

## Lab: same input, two workflows

*未熄* looked soft. To find out why, six shots with people in motion were submitted again with byte-identical requests (prompt, seed, duration, resolution, reference images) to a second H3 workflow on the same platform.

<a href="https://anetresearch.github.io/ANet-Entertainment/lab/"><img src="assets/readme/lab-sharpness.jpg" alt="Shot s05 at 100%: the INT8 workflow on the left, the enhanced-quality workflow on the right" /></a>

| Shot | Sharpness (Laplacian variance) | Change | Video bitrate, kb/s |
|---|---|---|---|
| s05 | 293 → **412** | +41% | 7,852 → 7,511 |
| s41 | 93 → **255** | +175% | 7,971 → 11,577 |
| s51 | 64 → **132** | +105% | 7,988 → 9,167 |
| s56 | 40 → **53** | +33% | 7,998 → 9,623 |
| s68 | 94 → **98** | +5% | 7,985 → 11,986 |
| s80 | 229 → **347** | +51% | 7,570 → 7,448 |

The H3 INT8 workflow used for the films is on the left of each arrow, the enhanced-quality H3 workflow on the right. Both output 1344×768 at 24 fps and cost the same, ¥0.05 per second, so the softness is not a resolution problem.

What this does not show: one take per shot is a sample, not a statistic; the same seed does not give the same picture on two workflows, so s41 and s68 differ in staging as well as sharpness; and the two fast-motion shots (s56, s68) gained least.

**[Open the interactive comparison](https://anetresearch.github.io/ANet-Entertainment/lab/)** for synced side-by-side playback, a pixel loupe and a wipe. Raw clips, request records and the measuring script are in [`lab/`](lab).

## Make your own shot

The whole pipeline is in [`tools/`](tools). You need Python 3.10+ with `requests` and `Pillow`, `ffmpeg` for editing, an AutoDL API token and an image-model key.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/ANetResearch/ANet-Entertainment
cd ANet-Entertainment && git sparse-checkout set tools series refs assets
cp tools/config.example.json tools/config.json      # fill in your keys; this file is git-ignored

python tools/pipeline.py frames 1 --only s01         # draw the storyboard frame of episode 1, shot s01
python tools/pipeline.py videos 1 --only s01 --dry   # print the exact prompt and inputs, spend nothing
python tools/pipeline.py videos 1 --only s01         # shoot it: frame + 1 to 4 random reference images
python tools/pipeline.py status                      # money spent against the budget in config.json
```

The sparse clone matters: the full repository carries about 13 GB of clips. [`docs/pipeline.md`](docs/pipeline.md) walks through scripts, storyboards, takes, audio checks, editing, narration and the looping score.

## How a film gets made

```mermaid
flowchart LR
  A["Script<br/>series/epNN.json"] --> B["Storyboard frame<br/>gpt-image"]
  R["Reference images<br/>refs/"] --> C
  B --> C["Video take<br/>MiniMax H3, 6 to 15 s, native audio"]
  C --> D["Audio check<br/>dialogue transcript, music detection"]
  D --> E["Cut<br/>tools/edit_film2.py"]
  V["Narration<br/>IndexTTS2"] --> E
  M["Looping score<br/>music/loops"] --> E
  E --> F["Release + site"]
```

Every take keeps its record: the full prompt, the seed and the list of input images are in `episodes/<id>/prompts/`. The picked take of each shot is in `clips/`, the others in `alt/`.

## Repository layout

| Path | What is in it |
|---|---|
| [`site/`](site) | The website (React, Tailwind, shadcn/ui). Add a title by adding one entry to [`site/src/data/catalog.ts`](site/src/data/catalog.ts) |
| [`series/`](series) | Series bible and one script per title: shot length, storyboard prompt, action, dialogue, narration |
| [`episodes/`](episodes) | Per title: picked clips, alternate takes, storyboards, submitted prompts, audio checks |
| [`film/`](film) | *未熄*: treatment, shot design pass, cut lists, music cues, narration audio |
| [`music/`](music) | Eight score themes as stems and 12-second seamless loops |
| [`refs/`](refs) | Character, location and prop reference images with an index |
| [`lab/`](lab) | Experiments, starting with the workflow comparison above |
| [`tools/`](tools) | The generation, checking and editing pipeline |
| [`kllm/`](kllm) | kLLM comparison-page generator and A05 series workflows |
| [`docs/`](docs) | Guides |

## kLLM samples

kLLM is ANet Research's inference engine. It ships as a single executable, reads the model publisher's original weights and speaks the ComfyUI workflow interface. For video it runs MiniMax H3 reference-to-video on a single RTX 4080 SUPER class card. This repository publishes its samples with measured wall time and peak memory for each.

| Where | What |
|---|---|
| Release [`kllm-samples`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/kllm-samples) | Samples from existing test reports, files as returned, including third-party outputs kept for comparison |
| Release [`kllm-rc4-runs`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/kllm-rc4-runs) | Every measured run of the 0.2.9-rc.4 development build, appended as testing continues |
| Release [`kllm-rc4-full`](https://github.com/ANetResearch/ANet-Entertainment/releases/tag/kllm-rc4-full) | Full-series runs of 0.2.9-rc.4 on a single 32 GB card through the ComfyUI interface |
| [Comparison page](https://anetresearch.github.io/ANet-Entertainment/kllm/) | Key-frame comparison of the samples by scheme and synchronized playback; the data is encrypted and needs an access key |
| [`kllm/README.md`](kllm/README.md) | The comparison page, the releases and how to verify downloads (in Chinese) |

## Built with

The site follows four open projects, each used for one job:

- Charts and tables: [Lieflat Charts](https://github.com/larashero3-dotcom/lieflat-charts), mono palette, templates F5, F6 and F12
- Motion: [transitions.dev](https://github.com/Jakubantalik/transitions.dev) recipes and motion tokens
- Icons: [morphicons](https://github.com/guillermolg00/morphicons) with Lucide icon data
- Components: [shadcn/ui](https://ui.shadcn.com) on Base UI

Licences and attributions are in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## Contributing

Issues and pull requests are welcome: a better cut, a subtitle fix, a translation, a new experiment for the lab. For anything that spends generation budget, open an issue first.

## Disclaimer

These are fan works. Characters and plots are original and are not affiliated with or endorsed by the makers of *The Wandering Earth*.
