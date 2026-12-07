#!/usr/bin/env python3
"""《流浪地球3 · ANet 版》先导片：定妆参考图、逐镜分镜图、文字卡、台本文档。
usage:
  we3.py refs  [--only a,b] [--force]      reference sheets -> refs/we3/*.png
  we3.py frames [--only 001,002] [--force] [--workers 8]   storyboard frames -> episodes/we3/storyboard/NNN.png
  we3.py docs                              series/we3/剧本.md, 分镜.md
Characters are drawn as original faces: no actor's likeness is requested anywhere in the prompts."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(f"{ROOT}/series/we3/we3.json"))
FONT_B = os.path.expanduser("~/.local/share/fonts/NotoSansCJKsc-Bold.otf")
FONT_R = os.path.expanduser("~/.local/share/fonts/NotoSansCJKsc-Regular.otf")
CARD = ("黑场", "字幕条", "片名", "片尾卡")

STYLE = ("风格：硬科幻灾难大片的电影剧照，真人实拍质感（不是概念图，不是插画，不是游戏渲染），变形宽银幕镜头，细微胶片颗粒，重工业的粗粝质感，"
         "设备表面有磨损、油污、冰霜和手写标签。地表是冰蓝灰与发动机的蓝白光，地下城是暖橙色灯牌与蒸汽，危机时是红色警示光。"
         "只出现写到的人物和物体。单幅画面，不分格，不拼图。人物是原创面孔的东亚演员，不模仿任何真实演员或公众人物的长相。16:9 横构图，画面内没有任何文字、字幕、水印。")

REFS = {
    "liuqi": ("人物定妆参考图：刘启，24 岁中国男青年，瘦高，短发乱，胡子拉碴，眼下有青色，表情倦而倔。上半身穿橙灰色旧工装棉服，胸口有抢修队臂章。"
              "同一张图里左侧是正面半身，右侧是他穿厚重外骨骼防护服、戴透明面罩头盔的全身。中性灰背景，均匀光。"),
    "dingling": ("人物定妆参考图：丁零，19 岁中国男青年，个子不高，偏瘦，头发略长盖住眉毛，眼睛亮，嘴角带一点不服气。穿洗得发白的墨绿色旧棉衣，袖口磨破。"
                 "同一张图里左侧是正面半身，右侧是他穿厚重外骨骼防护服、戴透明面罩头盔的全身。中性灰背景，均匀光。"),
    "duoduo": ("人物定妆参考图：韩朵朵，20 岁中国女青年，齐肩短发，圆脸，眼神沉稳，穿深蓝色旧呢子外套，脖子上挂一副监听耳机。"
               "同一张图里左侧是正面半身，右侧是侧面半身。中性灰背景，均匀光。"),
    "hao": ("人物定妆参考图：郝晓晞，六十多岁中国女性，花白头发一丝不乱地盘在脑后，身板笔直，面容清瘦克制，穿深灰色旧式正装外套，脖子上挂一把钥匙。"
            "同一张图里左侧是正面半身，右侧是侧面半身。中性灰背景，均匀光。"),
    "laohe": ("人物定妆参考图：老何，58 岁中国男性，敦实，圆脸，花白寸头，皮肤粗糙，笑纹很深，穿油渍斑斑的蓝色工装，系一条旧围裙。"
              "同一张图里左侧是正面半身，右侧是侧面半身。中性灰背景，均匀光。"),
    "zhou": ("人物定妆参考图：一位八十多岁的中国老年男性官员，原创面孔，瘦削，白发稀疏，眼神温和疲惫，穿深色中山装式外套，手里拿一副老花镜。"
             "同一张图里左侧是正面半身，右侧是侧面半身。中性灰背景，均匀光。"),
    "girl": ("人物定妆参考图：一个八九岁的小女孩，裹着明显大一号、打着补丁的旧防寒服，戴毛线帽和厚手套，脸冻得发红，手里一支手电筒。"
             "同一张图里左侧是正面全身，右侧是侧面半身。中性灰背景，均匀光。"),
    "robot": ("道具定妆参考图：一台老旧的门框形四足工程机器人，像一个会走路的钢铁门框，方正的框架，四条粗短的机械腿，顶梁中央一只单眼摄像头发白光（不是红色），"
              "胸口有一个卡槽和一块小屏幕，漆面斑驳，落满灰，贴着一张“报废”样式的黄色标签（标签上不要可读文字）。三视图：正面、侧面、四分之三。中性灰背景。"),
    "box": ("道具定妆参考图：一只巴掌大的手工焊接铁盒子对讲机，粗糙的钢板外壳，焊缝歪歪扭扭，顶上一颗琥珀色的小灯，侧面伸出两根导线和一个旧耳机插孔。"
            "三视图：正面、侧面、放在手掌上的比例图。中性灰背景，均匀光。"),
    "moss": ("道具定妆参考图：一只工业监控摄像头，黑色金属外壳，正中一只发红光的圆形镜头，镜头里有一圈一圈的同心光环。"
             "同一张图里左侧是摄像头装在天花板角落的样子，右侧是一整面黑色屏幕中央只显示这只红色镜头。"),
    "card": ("道具定妆参考图：一张巴掌大的黑色硬质卡片，哑光表面，一角有一圈金色金属触点，像一张加厚的存储卡。三视图：正面、背面、捏在手指间的比例图。中性灰背景。"),
    "suit": ("道具定妆参考图：重型外骨骼防护服，全封闭，厚重的灰白色硬壳带橙色警示条，背后有方形维生背包，四肢外侧是液压外骨骼支架，透明弧形面罩头盔，"
             "腰间挂安全绳和液压扳手。正面、侧面、背面三视图。中性灰背景。"),
    "loc_engine": ("场景定妆参考图：冰封大地上的一座行星发动机，山一样巨大的梯形钢铁基座，顶部喷出一道直冲夜空的蓝白色等离子光柱，基座外壁上有细如发丝的检修廊和灯点，"
                   "旁边立着一根细长的桁架检修塔。远处地平线上还有一排同样的光柱。夜，冰蓝灰色调。大全景。"),
    "loc_duty": ("场景定妆参考图：行星发动机的值班室，圆形的金属房间，一圈老式仪表盘和显示屏，中间一张折叠桌，墙上贴着泛黄的表格，一扇厚重的气密门在左侧，"
                 "一扇小窗外是蓝白色的光柱。天花板角落有一只小摄像头。暖色的工作灯。全景。"),
    "loc_city": ("场景定妆参考图：地下城的中央广场，巨大的地下空间，四周是层层叠叠的暖橙色灯牌、小吃铺和蒸汽，头顶是密密麻麻的管道和钢梁，广场尽头一块大屏幕，"
                 "广场一侧有一间带玻璃窗的小广播站。拥挤，旧，有生活气。全景。"),
    "loc_archive": ("场景定妆参考图：地下城的档案馆，一排排高大的铁皮档案柜伸进黑暗里，窄窄的过道，尽头一张旧木桌，一盏绿色灯罩的台灯是唯一的光源，桌上有一台老式磁带机。全景。"),
    "loc_ruin": ("场景定妆参考图：一间废弃了很多年的环形发动机值班大厅，穹顶塌了一半，雪从缺口落进来，一排排蒙着白霜的操作台，地上是碎冰和锈。冷，静，蓝灰色调，一束天光。全景。"),
}

WHO = [("刘启", "liuqi"), ("丁零", "dingling"), ("朵朵", "duoduo"), ("郝晓晞", "hao"), ("老何", "laohe"), ("周喆直", "zhou"), ("女孩", "girl"),
       ("机器人", "robot"), ("单眼", "robot"), ("铁盒", "box"), ("盒子", "box"), ("红色镜头", "moss"), ("红色的镜头", "moss"), ("摄像头", "moss"), ("红点", "moss"),
       ("卡片", "card"), ("防护服", "suit"), ("面罩", "suit")]
LOCK = [("检修廊", "loc_engine"), ("检修塔", "loc_engine"), ("桅杆", "loc_engine"), ("塔顶", "loc_engine"), ("临汾发动机", "loc_engine"), ("济宁发动机。", "loc_engine"),
        ("值班室", "loc_duty"), ("主控台", "loc_duty"), ("主屏", "loc_duty"), ("广场", "loc_city"), ("地下城", "loc_city"), ("广播站", "loc_city"),
        ("档案馆", "loc_archive"), ("磁带", "loc_archive")]
SCENE_LOC = {"序": "loc_ruin", "十五": "loc_ruin", "二": "loc_engine", "三": "loc_city", "四": "loc_duty", "六": "loc_duty", "七": "loc_city", "八": "loc_archive",
             "九": "loc_archive", "十": "loc_duty"}
FOREIGN = ("沧州", "天津", "白城", "203", "阿拉斯加", "圣路易斯", "哈尔滨", "西伯利亚", "白令", "一间又一间", "沿途")


def refs_of(sc, sh):
    key = sc["title"].split("｜")[0]
    txt = sh["pic"] + " " + " ".join(w for w, _ in sh["say"])
    out = []
    for k, r in WHO:
        if k in txt and r not in out:
            out.append(r)
    loc = next((r for k, r in LOCK if k in sh["pic"]), None)
    if loc is None and not any(f in sh["pic"] + sh["cap"] for f in FOREIGN) and "资料画面" not in sh["size"] and "太空" not in sh["size"]:
        loc = SCENE_LOC.get(key)
    if "资料画面" in sh["size"] and "周喆直" not in txt and key == "八":
        loc = None
    if key in ("二", "十一", "十二", "十四") and ("刘启" in txt or "丁零" in txt) and loc == "loc_engine" and "suit" not in out:
        out.append("suit")
    out = out[:3] + ([loc] if loc else [])
    return out[:4]


# Picture wording for the image model where the script's own wording trips its safety filter (the script text is unchanged).
SAFE = {"078": "一只方形的灰色工程设备箱放在金属地面上，箱盖上有黄黑相间的警示条和一个三角形警示符号，旁边是几只穿工作靴的脚。",
        "080": "一只戴厚手套的手握着一个带保护盖的红色工业按钮开关，拇指悬在按钮上方，背景是昏暗的管道。",
        "109": "地下城里，许多市民站在一扇巨大的钢铁闸门前仰头望着它，一位母亲抱着孩子站在人群中。",
        "118": "地下城广场上，一群年轻人肩并肩站在一起，对面站着一群中年人和老人，双方隔着几步距离互相看着，气氛紧张，地上放着一把吉他。",
        "126": "地下城广场上，一位老人把自己的棉袄披在面前一个少年的肩上，两人对视，周围的人安静地看着。"}


def prompt_of(sc, sh):
    rs = refs_of(sc, sh)
    names = {"liuqi": "刘启", "dingling": "丁零", "duoduo": "韩朵朵", "hao": "郝晓晞", "laohe": "老何", "zhou": "周喆直", "girl": "女孩", "robot": "门框机器人（图恒宇）",
             "box": "手工铁盒对讲机", "moss": "红色镜头（MOSS）", "card": "黑色卡片", "suit": "外骨骼防护服"}
    legend = "；".join(f"第{i + 1}张参考图是{names.get(r, '场景')}" + ("，只参考形象" if r in names else "，只参考环境与光线") for i, r in enumerate(rs))
    extra = ""
    if "资料画面" in sh["size"]:
        extra = " 画面是新闻或录像资料的质感：轻微压缩噪点和扫描线。" if "4:3" not in sh["pic"] else " 画面是老录像带质感，褪色，带扫描线。"
    return (f"电影分镜剧照。场景：{sc['place']}，{sc['when']}。景别：{sh['size']}。画面：{SAFE.get(sh['id'], sh['pic'])} 构图与机位：{sh['cam']}"
            + extra + (f"（{legend}。）" if legend else "") + STYLE), rs


def run_jobs(jobs, name, a):
    jf = f"{ROOT}/episodes/we3/{name}_jobs.json"; os.makedirs(os.path.dirname(jf), exist_ok=True)
    json.dump(jobs, open(jf, "w"), ensure_ascii=False, indent=1)
    cmd = [sys.executable, f"{ROOT}/tools/gen_image.py", jf, "--workers", a.get("workers", "8")]
    if a.get("only"): cmd += ["--only", a["only"]]
    if a.get("force"): cmd += ["--force"]
    subprocess.run(cmd, cwd=ROOT)


def card(sh, out):
    im = Image.new("RGB", (1600, 900), (10, 10, 12)); d = ImageDraw.Draw(im)
    big, small = ImageFont.truetype(FONT_B, 64), ImageFont.truetype(FONT_R, 30)
    txt = sh["cap"] or {"片名": "流浪地球3 · ANet 版", "片尾卡": "流浪地球3 · ANet 版"}.get(sh["size"], "")
    if sh["size"] == "片名":
        for i, w in enumerate(("历史", "当下", "未来")):
            d.text((800, 250 + i * 70), w, font=small, fill=(120, 120, 124), anchor="mm")
    if sh["size"] == "黑场" and "历史" in sh["pic"]:
        txt = "都是同一次接力"
    if txt:
        d.text((800, 480), txt, font=big, fill=(240, 239, 235), anchor="mm")
    sub = {"片名": "先导片", "片尾卡": "先导片 · 概念台本，尚未拍摄"}.get(sh["size"])
    if sub:
        d.text((800, 560), sub, font=small, fill=(150, 150, 154), anchor="mm")
    d.text((40, 850), sh["size"], font=small, fill=(70, 70, 74), anchor="lm")
    im.save(out)


def cmd_refs(a):
    jobs = [{"id": k, "out": f"refs/we3/{k}.png", "prompt": v + " 画面内没有任何文字和水印。人物是原创面孔，不模仿任何真实演员或公众人物的长相。", "size": "1536x1024"} for k, v in REFS.items()]
    run_jobs(jobs, "refs", a)


def cmd_frames(a):
    jobs = []; os.makedirs(f"{ROOT}/episodes/we3/storyboard", exist_ok=True)
    for sc in D["scenes"]:
        for sh in sc["shots"]:
            out = f"episodes/we3/storyboard/{sh['id']}.png"
            if sh["size"] in CARD:
                card(sh, f"{ROOT}/{out}"); continue
            p, rs = prompt_of(sc, sh)
            jobs.append({"id": sh["id"], "out": out, "prompt": p, "size": "1536x864" if False else "1536x1024", "inputs": [f"refs/we3/{r}.png" for r in rs]})
    for j in jobs:
        j["size"] = "2048x1152"
    run_jobs(jobs, "storyboard", a)


def clock(t):
    return f"{t // 60}:{t % 60:02d}"


def cmd_docs(a):
    out = f"{ROOT}/series/we3"
    L = [f"# 《{D['title']}》{D['sub']}", "", f"> {D['tagline']}", "", f"{D['shots']} 镜，{clock(D['seconds'])}。概念台本，尚未拍摄。", "", "## 一句话", "", D["logline"], "", "## 想说的事", "", D["theme"], "",
         "## 结构", "", D["structure"], "", "## 人物", "", "| 人物 | 来源 | 身份 | 怎么说话 |", "|---|---|---|---|"]
    for c in D["cast"]:
        L.append(f"| {c['name']} | {'前作人物' if c['canon'] else '本片原创'} | {c['role']} | {c['voice']} |")
    L.append("")
    for sc in D["scenes"]:
        L += [f"## {sc['title']}", "", f"**{sc['place']}｜{sc['when']}｜{sc['line']}线｜{clock(sc['start'])} 起，{sc['seconds']} 秒**", "", f"*{sc['purpose']}*", ""]
        for sh in sc["shots"]:
            if sh["cap"]:
                L += [f"【字幕】{sh['cap']}", ""]
            if sh["pic"]:
                L += [f"△ {sh['pic']}", ""]
            for w, l in sh["say"]:
                L += [f"**{w}**：{l}", ""]
    open(f"{out}/剧本.md", "w").write("\n".join(L))
    L = [f"# 《{D['title']}》分镜表", "", f"{D['shots']} 镜，{clock(D['seconds'])}。分镜图在 `episodes/we3/storyboard/`。", ""]
    t = 0
    for sc in D["scenes"]:
        L += [f"## {sc['title']}（{sc['place']}，{sc['when']}）", "", "| 镜号 | 时间 | 时长 | 景别 | 画面 | 运镜 | 声音 | 台词 / 字幕 |", "|---|---|---|---|---|---|---|---|"]
        for sh in sc["shots"]:
            say = "<br>".join(f"{w}：{l}" for w, l in sh["say"]) + (f"<br>【字幕】{sh['cap']}" if sh["cap"] else "")
            L.append(f"| {sh['id']} | {clock(t)} | {sh['dur']}s | {sh['size']} | {sh['pic']} | {sh['cam']} | {sh['snd']} | {say} |")
            t += sh["dur"]
        L.append("")
    open(f"{out}/分镜.md", "w").write("\n".join(L))
    print("docs written")


if __name__ == "__main__":
    args = sys.argv[2:]; a = {}
    for i, x in enumerate(args):
        if x == "--force": a["force"] = True
        elif x in ("--only", "--workers"): a[x[2:]] = args[i + 1]
    {"refs": cmd_refs, "frames": cmd_frames, "docs": cmd_docs}[sys.argv[1]](a)
