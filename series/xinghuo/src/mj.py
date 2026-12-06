"""Helpers for the format-3 episode sources (ai-manju-skills / xingji-manju layout: A = storyboard frame, B = timed video block)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ICE = "S01 行星发动机脚下的夜间冰原：正北（画面纵深）是山一样大的行星发动机，蓝白色等离子光柱直冲夜空，是全场主光；西侧（画左）四百米外是地下城闸门，东侧（画右）是三枚冒着余烬的黑色空降舱；冰面蓝灰，吹雪贴地流动。"
GATE = "S02 地下城闸门外：二十米高的对开钢闸门嵌在冰脊里，门楣一排暖黄钠灯，门框右侧齐人高处嵌着MOSS的红色镜头，门框上方一只灰色扩音器；门前是压实的冰面。"
BRIDGE = "S03 战舰教堂式舰桥：黑铁肋拱顶，纵深尽头是尖拱巨窗，窗外是冰封的白色行星（冷蓝主光来自舷窗）；中央是五级台阶的指挥讲坛，两侧是黄铜控制台和成簇的蜡烛（暖金辅光）。"
AX_ICE = "轴线：地球人（阿牧、小满、螺丝）始终在画左、面朝画右；帝国人始终在画右、面朝画左；发动机光柱在背景。左右不互换。"
AX_BR = "轴线：舷窗在纵深，薇拉在画面中央，赫克斯在画左，卡修斯在画右。左右不互换。"
NO = "禁止多出人物，禁止人物左右换位，禁止字幕和文字。"
SHOTS = []


def G(t0, t1, pic, cam, snd, gist, say=(), no="", must="", pos=None):
    return {"t": [t0, t1], "pic": pic, "cam": cam, "snd": snd, "gist": gist, "say": [list(x) for x in say], "no": (no + " " + NO).strip(), "must": must, "pos": pos}


def K(name, scene, dur, fr, refs, A, segs, keep=(), bg=None, ax=None, lip=None, note=""):
    """A = (画面, 表情, 机位, 光线). Shot ids are assigned in order."""
    sid = f"s{len(SHOTS)+1:02d}"
    bgs = {"S01": ICE, "S02": GATE, "S03": BRIDGE}
    axs = {"S01": AX_ICE, "S02": AX_ICE, "S03": AX_BR}
    for g in segs:
        g["pos"] = g["pos"] or ax or axs.get(scene, "按首帧站位，不换位。")
    assert segs[0]["t"][0] == 0 and segs[-1]["t"][1] == dur and all(a["t"][1] == b["t"][0] for a, b in zip(segs, segs[1:])), sid
    assert len(fr) <= 4 and len(refs) <= 5, sid
    SHOTS.append({"id": sid, "name": name, "scene": scene, "dur": dur, "fr": fr, "refs": refs, "bg": bg or bgs[scene],
                  "A": dict(zip(("pic", "face", "cam", "light"), A)), "segs": segs, "keep": list(keep), "note": note})
    return sid


def save(n, meta):
    d = {"format": 3, **meta, "shots": SHOTS}
    json.dump(d, open(os.path.join(HERE, "..", f"ep{n:02d}.json"), "w"), ensure_ascii=False, indent=1)
    total = sum(s["dur"] for s in SHOTS)
    words = sum(len(l) for s in SHOTS for g in s["segs"] for _, l in g["say"])
    print(f"ep{n:02d}: {len(SHOTS)} shots, {total}s, lines {words} chars")
