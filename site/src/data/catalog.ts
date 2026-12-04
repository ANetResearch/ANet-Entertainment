// The catalogue. To publish a new title, add one entry to `works` (and its poster under public/media/<id>/):
// the home grid, the filter tabs and the /watch/<id> page are all generated from this list.
import g from "./generated.json"

export const REPO = "https://github.com/ANetResearch/ANet-Entertainment"
const REL = `${REPO}/releases`

export type Episode = { n: number; title: string; concept: string; logline: string; seconds: number; shots: number; size_mb: number; src: string; poster: string; subtitles: string | null }
export type Version = { tag: string; label: string; note: string; file: string; size_mb: number }
export type Kind = "film" | "series" | "special"
export type Work = {
  id: string
  kind: Kind
  title: string
  en: string
  year: number
  tagline: string
  synopsis: string[]
  seconds: number
  shots: number
  aspect: string
  poster: string
  hero?: string
  stills?: string[]
  /** Streamable source for the in-page player. */
  src?: string
  /** Chinese subtitle track (WebVTT, same origin). */
  subtitles?: string
  srcNote?: string
  episodes?: Episode[]
  versions?: Version[]
  facts: [string, string][]
  links: { label: string; url: string }[]
  acts?: { name: string; shots: number; seconds: number }[]
}

export const kindLabel: Record<Kind, string> = { film: "短片", series: "剧集", special: "番外" }

const xinghuo: Work = {
  id: "xinghuo", kind: "series", title: "星火燎银河", en: "A Spark Across the Galaxy", year: 2026,
  tagline: "小同志，银河见。",
  synopsis: [
    "流浪中的地球一头撞进第 41 个千年的银河。阿斯塔特要对它执行灭绝令，一个修网的工程师用一份“谁也不用听谁的”握手协议，把铁人、机械神教、兽人和星灵一个个接进同一张网。",
    "六十集男频爽剧，每集三分半。《流浪地球》《战锤 40K》《星际争霸》同人，人物与情节原创。完整的六十集提纲和已拍各集的分镜台词本在剧本页。",
  ],
  seconds: g.xinghuo.seconds, shots: g.xinghuo.shots, aspect: "16:9",
  poster: "media/xinghuo/poster.jpg",
  episodes: g.xinghuo.episodes,
  srcNote: "页内播放的是 1280 宽的网络版；原画质文件在发布页。",
  facts: [["已出片", `${g.xinghuo.episodes.length} / 60 集`], ["镜头", `${g.xinghuo.shots}`], ["风格", "科幻战争"], ["字幕", "中文"]],
  links: [
    { label: "六十集剧本", url: `${import.meta.env.BASE_URL}script/xinghuo/` },
    { label: "发布页", url: `${REL}/tag/xinghuo-v1` },
    { label: "原始片段", url: `${REPO}/tree/main/episodes/xh01` },
  ],
}

export const works: Work[] = [
  ...(g.xinghuo.episodes.length ? [xinghuo] : []),
  {
    id: "weixi", kind: "film", title: "未熄", en: "Unextinguished", year: 2026,
    tagline: "没有谁是光，我们只是不肯熄。",
    synopsis: [
      "MOSS 判了地球死刑，然后沉默。一个没见过太阳的少年、一台报废的维修机器人，和一群凡人，把手伸向了彼此。",
      "对手不是“邪恶的 AI”，而是“所有人只对着一个中心说话”这件事本身。片中没有一个英雄独自解决问题：人做不到的地方机器去，机器看不见的地方人来补，每一份付出都被记住。",
    ],
    seconds: g.weixi.seconds, shots: g.weixi.shots, aspect: "2.39:1",
    poster: "media/weixi/poster.jpg", hero: "media/weixi/hero.jpg",
    stills: [1, 2, 3, 4, 5, 6].map((i) => `media/weixi/still${i}.jpg`),
    src: "media/weixi/weixi-v3-web.mp4", subtitles: "media/weixi/weixi-v3.zh.vtt",
    srcNote: "页内播放的是 1280 宽的网络版；原画质文件在发布页。",
    acts: g.weixi.acts,
    versions: [
      { tag: "weixi-v3", label: "电影版 v3", note: "82 个镜头重新设计并重拍，旁白、配乐、字幕，2.39:1", file: "weixi-short-film-v3.mp4", size_mb: g.weixi.size_mb },
      { tag: "weixi-v2", label: "剪辑版 v2", note: "伪纪录片风格，重剪并补拍 23 个镜头", file: "weixi-short-film-v2.mp4", size_mb: 482 },
      { tag: "weixi-v1", label: "剪辑版 v1", note: "伪纪录片风格初剪", file: "weixi-short-film-v1.mp4", size_mb: 414 },
    ],
    facts: [["镜头", `${g.weixi.shots}`], ["旁白", "17 句"], ["配乐", "8 个主题"], ["字幕", "中文"]],
    links: [
      { label: "创作说明", url: `${REPO}/blob/main/film/TREATMENT.md` },
      { label: "分镜脚本", url: `${REPO}/blob/main/series/ep14.json` },
      { label: "原始片段", url: `${REPO}/tree/main/episodes/ep14` },
    ],
  },
  {
    id: "series", kind: "series", title: "未熄之网", en: "The Net That Stayed Lit", year: 2026,
    tagline: "十二集，把一张不属于任何人的网讲清楚。",
    synopsis: [
      "故事贴着《流浪地球》的事件线讲一条原创支线：MOSS 沉默之后，一群小人物用回收的旧机器搭起一张不属于任何人的网，把孤立的地下城重新连了起来。",
      "每集讲透一个概念，从自证明身份、能力发现、任务委派，到可验证回执、窄腰协议和开放治理。伪纪录片体，只有现场对白和环境声。",
    ],
    seconds: g.series.seconds, shots: g.series.shots, aspect: "16:9",
    poster: "media/series/poster.jpg",
    episodes: g.series.episodes,
    srcNote: "剧集直接从发布页播放，文件较大；个别浏览器不支持时请下载观看。",
    facts: [["集数", "12"], ["镜头", `${g.series.shots}`], ["风格", "伪纪录片"], ["字幕", "第 5–12 集"]],
    links: [
      { label: "系列设定", url: `${REPO}/blob/main/series/bible.md` },
      { label: "发布页", url: `${REL}/tag/series-v1` },
      { label: "原始片段", url: `${REPO}/tree/main/episodes` },
    ],
  },
  {
    id: "sp01", kind: "special", title: "第一页", en: "Page One", year: 2026,
    tagline: "“爸爸，550W 会不会有一天有自己的想法呀？”",
    synopsis: [
      "2048 年，一个六岁的女孩问了父亲一个问题。父亲笑了，却把她的画贴进了笔记本的第一页，并在 MOSS 反叛之前开始研究一种由许多小机器自证身份、彼此发现、分工协作、留下回执的网络。",
      "二十七年后，这句话应验了。片中交代了波爷交给阿牧的那只旧铁盒的来历。",
    ],
    seconds: g.sp01.seconds, shots: g.sp01.shots, aspect: "16:9",
    poster: "media/sp01/poster.jpg", src: g.sp01.src,
    srcNote: "粗剪版，无字幕、无配乐，直接从仓库播放；个别浏览器不支持时请下载观看。",
    facts: [["镜头", `${g.sp01.shots}`], ["年代", "2048 – 2078"], ["版本", "粗剪"], ["字幕", "无"]],
    links: [
      { label: "创作说明", url: `${REPO}/blob/main/episodes/sp01/TREATMENT.md` },
      { label: "分镜脚本", url: `${REPO}/blob/main/series/sp01.json` },
      { label: "原始片段", url: `${REPO}/tree/main/episodes/sp01` },
    ],
  },
]

export const featured = works.find((w) => w.id === "weixi")!
export const work = (id: string) => works.find((w) => w.id === id)
export const releaseFile = (tag: string, file: string) => `${REL}/download/${tag}/${file}`
export const releasePage = (tag: string) => `${REL}/tag/${tag}`

export type LabShot = (typeof g.lab_zm_u24)[number]
export const lab = {
  id: "zm-u24",
  title: "INT8 与“升级画质”，同一份输入",
  shots: g.lab_zm_u24,
  a: { key: "int8" as const, name: "INT8", workflow: "minimax_h3_adl_int8", full: "H3 官方 INT8 非剪枝版" },
  b: { key: "u24" as const, name: "U24", workflow: "minimax_h3_zm_u24", full: "H3 多图多音频生视频 · 升级画质" },
}
