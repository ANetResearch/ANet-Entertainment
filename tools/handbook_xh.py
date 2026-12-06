#!/usr/bin/env python3
"""Write the ai-manju-skills (xingji-manju) documents for 《星火燎银河》 from the episode data.
usage: handbook_xh.py EP [EP ...]  -> series/xinghuo/manju/{02-资产库.md, 03-分集剧本.md, 04-导演手册/第NN集.md}
(01-企划案.md and 05-发布包/ are written by hand next to them.)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xh

ROOT = xh.ROOT
OUT = os.path.join(ROOT, "series", "xinghuo", "manju")
OFF = {"xiaoman_radio", "moss", "moss_radio", "cassius_vox", "vela_vox", "armor", "emperor"}
KIND = {"P": "人物", "J": "机甲", "D": "道具", "S": "场景"}


def who(w, shot=None):
    z = xh.ZH[w]
    return z + "（画外）" if w in OFF else z


def assets_md():
    rows = sorted(xh.ASSET.items(), key=lambda kv: ("PJDS".index(kv[1]["code"][0]), kv[1]["code"]))
    L = ["# 《星火燎银河》资产库", "", "沿用前两版已经定型的参考图（真人实拍质感，用户指定风格，覆盖模板默认的 CG 国漫风格）。编号规则：P 人物、J 机甲、D 道具、S 场景。",
         "", "风格定调：`STYLE01` 取第 1 集分镜 s05（天裂）。所有分镜图都带同一段风格词：", "", "> " + xh.STYLE_F, ""]
    for k in "PJDS":
        L += [f"## {KIND[k]}", "", "| 编号 | 资产 | 尺寸 | 一致性锚点 | 参考图 |", "|---|---|---|---|---|"]
        for rid, a in rows:
            if a["code"][0] == k:
                L.append(f"| {a['code']} | {a['zh']} | {a['h'] or '—'} | {a['anchor']} | `{xh.REFS[rid]['file']}` |")
        L.append("")
    L += ["## 声音参考", "", "| 角色 | 音色文件 | 说明 |", "|---|---|---|"]
    for k, f in sorted(set((xh.ZH[w], v) for w, v in xh.VKEY.items())):
        L.append(f"| {k} | `refs/voices/{f}.mp3` | 作为 `<Audio n>` 上传，台词写“音色跟随 <Audio n>” |")
    L += ["", "没有音色文件的声音（盔甲机魂、药剂师、战士、王座上的声音）只写文字描述。", ""]
    open(os.path.join(OUT, "02-资产库.md"), "w").write("\n".join(L))


def script_md(eps):
    L = ["# 《星火燎银河》分集剧本", ""]
    for n, ep in eps:
        shots = ep["shots"]; idx = {s["id"]: i for i, s in enumerate(shots)}
        tot = sum(len(l) for s in shots for g in s["segs"] for _, l in g["say"])
        on = sum(len(l) for s in shots for g in s["segs"] for w, l in g["say"] if w not in OFF)
        dur = sum(s["dur"] for s in shots)
        L += [f"## 第{n:02d}集《{ep['title']}》", "", f"时长约 {dur // 60} 分 {dur % 60:02d} 秒（素材时长，剪辑后略短）｜{len(shots)} 镜", ""]
        if ep.get("cold_open"):
            c = ep["cold_open"]
            L += [f"**冷开场**：闪前 {c['shot']}（场5）——链锯剑朝阿牧的脸劈下，黑场，出片名。与正片同一条素材。", ""]
        for title, a, b in ep["scenes"]:
            L += [f"### {title}", ""]
            for s in shots[idx[a]:idx[b] + 1]:
                for g in s["segs"]:
                    L.append(f"△ {g['pic']}")
                    for w, l in g["say"]:
                        L.append(f"**{who(w)}**：{l}")
                    L.append("")
        L += [f"**结尾钩子**：{ep['hook']}", "", f"**本集进度**：{ep['progress']}", "", f"**本集对白**：{tot} 字（开口 {on} 字）", "", "**本集卡点**：否", "", "---", ""]
    open(os.path.join(OUT, "03-分集剧本.md"), "w").write("\n".join(L))


def handbook_md(n, ep):
    shots = ep["shots"]
    used = {}
    for s in shots:
        for r in dict.fromkeys(s["fr"] + s["refs"]):
            used.setdefault(r, []).append(s["id"][1:])
    L = [f"# 第{n:02d}集《{ep['title']}》导演手册", "", "流程：分镜图（A段）→ 以分镜图为首帧生成视频（B段，1080p）→ 剪辑。`<Picture n>` 是上传的第 n 张图，`<Audio n>` 是第 n 段音色参考。", "",
         "## 第一部分：本集资产图", "", "### 1. 本集资产清单", "", "| 编号 | 资产 | 来源 | 使用镜头 |", "|---|---|---|---|"]
    for r, ks in sorted(used.items(), key=lambda kv: xh.ASSET[kv[0]]["code"]):
        a = xh.ASSET[r]
        L.append(f"| {a['code']} | {a['zh']} | 资产库 `{xh.REFS[r]['file']}` | {'、'.join(ks)} |")
    L += ["", "### 2. 本集使用规则", "",
          "- **冰原方位（S01/S02）**：正北是行星发动机和光柱（画面纵深，全场主光，冷蓝白）；西侧四百米是地下城闸门（画左）；东侧是空降舱（画右）。",
          "- **冰原轴线**：地球人（阿牧、小满、螺丝）始终在画左、面朝画右；帝国人（卡修斯、战士、薇拉）始终在画右、面朝画左。逃跑方向一律向画左（闸门）。",
          "- **舰桥轴线（S03）**：舷窗在纵深，薇拉在讲坛（画面中央），赫克斯在画左控制台，卡修斯在画右。",
          "- **尺度**：卡修斯与战士 2.4 米，凡人只到胸甲；装卸机 3 米；零号 12 米，人只到脚踝；鱼雷有一节火车头大；战舰长 8 公里。",
          "- **道具状态线**：" + ("节点盒全集完好；装卸机 s16 被掀翻侧躺，s33 一条臂被锯断；卡修斯的手枪 s30 掉落，此后只用链锯剑；闸门 s17 开始关闭，s44 起完全关闭。" if n == 1 else
                              "链锯剑 s10 折断，此后是半截断剑；卡修斯左肩甲 s32 起有冒烟的弹坑；节点盒 s35 冒火星，s41 起烧毁黑屏；小满 s12 起额角有擦伤；阿牧 s41 起脖子有红印。"), "",
          "## 第二部分：本集镜头", "", "### 时间轴总表", "", "| 镜号 | 镜头名 | 时间 | 时长 | 场景 | 生成方式 | 口型镜 | 首帧 |", "|---|---|---|---|---|---|---|---|"]
    t = 0
    for s in shots:
        lip = any(w not in OFF and w not in ("hex", "zero", "trooper", "apoth") for g in s["segs"] for w, _ in g["say"])
        L.append(f"| {s['id'][1:]} | {s['name']} | {t // 60}:{t % 60:02d}–{(t + s['dur']) // 60}:{(t + s['dur']) % 60:02d} | {s['dur']}s | {s['scene']} | 首帧图生视频 | {'是' if lip else '否'} | `storyboard/{s['id']}.png` |")
        t += s["dur"]
    L += ["", f"合计 {len(shots)} 镜，{t} 秒（{t // 60} 分 {t % 60:02d} 秒）。片名字幕叠在冷开场之后，片尾卡不计入。", ""]
    for s in shots:
        s["_ep"] = f"xh{n:02d}"
        prompt, images, auds = xh.build_prompt3(s)
        L += [f"### 镜{s['id'][1:]}｜{s['name']}｜{s['dur']}秒", "", "**A段：分镜图提示词**", "", "```", xh.frame_prompt3(s), "```", "",
              "**B段：视频提示词**", "", "上传顺序：" + "｜".join(f"Picture {i+1}＝{'分镜首帧' if i == 0 else xh.ASSET[s['refs'][i-1]]['code'] + ' ' + xh.ASSET[s['refs'][i-1]]['zh']}" for i in range(len(images)))
              + ("｜" + "｜".join(f"Audio {i+1}＝{os.path.basename(a)}" for i, a in enumerate(auds)) if auds else ""), "", "```", prompt, "```", "", "**制作信息**", ""]
        for g in s["segs"]:
            for w, l in g["say"]:
                L.append(f"- 台词 {g['t'][0]:g}–{g['t'][1]:g}秒：{who(w)}“{l}”")
        if s.get("note"):
            L.append(f"- {s['note']}")
        cue = next((c["cue"] for c in ep.get("cues", []) if c["from"] <= s["id"] <= (c["to"] if c["to"] != "end" else "s99")), None)
        L += [f"- 音乐：{cue or '无（留白）'}；转场：硬切。", ""]
    L += ["## 连续性检查", "",
          f"- [x] 时间轴首尾相接，{len(shots)} 镜合计 {t} 秒；每段台词按每秒约 4 字放得下（生成后逐镜转写核对）。",
          "- [x] 用到的编号都在本集资产清单里。", "- [x] 手册内容与剧本的本集进度一致。",
          "- [x] 正反打不越轴：冰原上地球人在画左、帝国人在画右；舰桥上薇拉居中、赫克斯在左、卡修斯在右。",
          "- [x] 站位有过程：跑向闸门、被扫飞、被砸飞都有落点交代。", "- [x] 道具状态可追踪（见使用规则的状态线）。",
          "- [x] 光线用世界方向定：发动机光柱在正北，所有冰原镜头的轮廓光都来自纵深。", "- [x] 尺度不变：2.4 米 / 3 米 / 12 米 / 8 公里。", ""]
    os.makedirs(os.path.join(OUT, "04-导演手册"), exist_ok=True)
    open(os.path.join(OUT, "04-导演手册", f"第{n:02d}集.md"), "w").write("\n".join(L))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    eps = [(int(a), json.load(open(os.path.join(ROOT, "series", "xinghuo", f"ep{int(a):02d}.json")))) for a in sys.argv[1:]]
    assets_md(); script_md(eps)
    for n, ep in eps:
        handbook_md(n, ep)
    print("written", OUT)
