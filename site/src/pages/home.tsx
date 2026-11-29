import { useMemo, useState } from "react"
import { Icon } from "@/components/icon"
import { Reveal } from "@/components/motion/reveal"
import { SlidingTabs } from "@/components/motion/sliding-tabs"
import { Tilt } from "@/components/motion/tilt"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { WorkCard } from "@/components/work-card"
import { featured, kindLabel, lab, works, type Kind } from "@/data/catalog"
import { asset, clock } from "@/lib/format"
import { useLink } from "@/lib/router"

type Filter = "all" | Kind

function Hero() {
  const play = useLink(`/watch/${featured.id}`)
  const more = useLink("/#library")
  return (
    <section className="relative isolate overflow-hidden bg-[#141412] text-[#F0EFEB]" aria-label={`主打：${featured.title}`}>
      <img src={asset(featured.hero ?? featured.poster)} alt="" fetchPriority="high" className="absolute inset-0 -z-10 size-full object-cover" />
      <div className="hero-scrim absolute inset-0 -z-10" />
      <div className="mx-auto flex min-h-[min(78vh,720px)] max-w-[1240px] flex-col justify-end px-4 pt-40 pb-12 sm:px-6 sm:pb-16">
        <Reveal className="max-w-2xl">
          <div className="flex items-center gap-2 text-[11px] font-semibold tracking-[.14em] text-[#F0EFEB]/80 uppercase">
            <span className="size-1.5 rounded-full bg-signal" /> 主打 · {kindLabel[featured.kind]} · {featured.year}
          </div>
          <h1 className="mt-4 text-6xl leading-none font-extrabold tracking-[-0.04em] sm:text-8xl">{featured.title}</h1>
          <p className="mt-5 text-xl font-medium text-[#F0EFEB]/90 sm:text-2xl">{featured.tagline}</p>
          <p className="mt-4 max-w-xl text-sm leading-relaxed text-[#F0EFEB]/70 sm:text-base">{featured.synopsis[0]}</p>
          <div className="mt-7 flex flex-wrap items-center gap-3">
            <Button size="lg" className="h-11 rounded-full bg-[#F0EFEB] px-6 text-[15px] font-semibold text-[#1C1C1A] hover:bg-[#F0EFEB]/85" nativeButton={false} render={<a {...play} />}>
              <Icon name="play" size={17} /> 播放正片
            </Button>
            <Button size="lg" variant="ghost" className="h-11 rounded-full border border-[#F0EFEB]/30 px-5 text-[15px] text-[#F0EFEB] hover:bg-[#F0EFEB]/10 hover:text-[#F0EFEB]" nativeButton={false} render={<a {...more} />}>
              全部影片
            </Button>
            <span className="tnum ml-1 text-sm text-[#F0EFEB]/65">{clock(featured.seconds)} · {featured.shots} 个镜头 · {featured.aspect}</span>
          </div>
        </Reveal>
      </div>
    </section>
  )
}

function LabTeaser() {
  const to = useLink(`/lab/${lab.id}`)
  const gain = Math.round((lab.shots.reduce((s, x) => s + x.u24.lap_var / x.int8.lap_var, 0) / lab.shots.length - 1) * 100)
  const base = import.meta.env.BASE_URL
  return (
    <div className="grid gap-5 lg:grid-cols-[1.6fr_1fr]">
      <Tilt max={3}>
        <a {...to} className="group grid h-full overflow-hidden rounded-[24px] bg-card outline-none focus-visible:ring-2 focus-visible:ring-ring sm:grid-cols-2">
          <div className="relative min-h-52 overflow-hidden bg-black">
            <img src={asset("media/lab/zm_u24/poster.jpg")} alt="" loading="lazy" className="media-zoom absolute inset-0 size-full object-cover" />
          </div>
          <div className="flex flex-col p-7">
            <div className="kicker">实验 01 · 画质</div>
            <h3 className="mt-2 text-2xl leading-tight font-bold tracking-[-0.02em]">{lab.title}</h3>
            <p className="mt-3 text-sm leading-relaxed text-muted-foreground">六个镜头，提示词、种子、参考图逐字节相同，只换工作流。并排逐帧看，放大到像素看。</p>
            <div className="mt-auto flex items-end justify-between pt-6">
              <div>
                <div className="tnum text-4xl font-extrabold tracking-[-0.03em]">+{gain}%</div>
                <div className="src-line mt-1">平均清晰度 · 6 个镜头</div>
              </div>
              <span className="inline-flex items-center gap-1 text-sm font-semibold">
                打开对比 <span className="transition-transform duration-(--learn-in) ease-(--learn-ease) group-hover:translate-x-(--learn-shift)"><Icon name="arrow-right" size={15} /></span>
              </span>
            </div>
          </div>
        </a>
      </Tilt>
      <a href={`${base}kllm/`} className="group flex flex-col rounded-[24px] bg-card p-7 outline-none focus-visible:ring-2 focus-visible:ring-ring">
        <div className="kicker flex items-center gap-1.5"><Icon name="lock" size={13} /> 需访问密钥</div>
        <h3 className="mt-2 text-2xl leading-tight font-bold tracking-[-0.02em]">kLLM 样例对照</h3>
        <p className="mt-3 text-sm leading-relaxed text-muted-foreground">kLLM 视频生成各方案的实测出片：对比卡片、同步并排播放、按系列浏览。数据在浏览器内解密。</p>
        <span className="mt-auto inline-flex items-center gap-1 pt-6 text-sm font-semibold">
          进入 <span className="transition-transform duration-(--learn-in) ease-(--learn-ease) group-hover:translate-x-(--learn-shift)"><Icon name="arrow-right" size={15} /></span>
        </span>
      </a>
    </div>
  )
}

const pillars = [
  ["自证明身份", "名字不是别人发的。自己生成的密钥自己证明自己，谁都能验证，谁也无法吊销。"],
  ["能力发现", "发现是一次查询，不是一次引荐。喊出“谁能做这件事”，能做的那一个自己会应答。"],
  ["可验证回执", "每个节点为自己做过的事签一张回执，首尾相扣。账不锁在一个抽屉里，每家都拿着一页。"],
  ["开放治理", "一层轻薄的共享规则，不归任何人所有。正因为不是谁的，所以谁都能用。"],
]

export function Home() {
  const [f, setF] = useState<Filter>("all")
  const list = useMemo(() => works.filter((w) => f === "all" || w.kind === f), [f])
  const kinds = [...new Set(works.map((w) => w.kind))]
  return (
    <>
      <Hero />
      <div className="mx-auto max-w-[1240px] px-4 sm:px-6">
        <section id="library" className="scroll-mt-20 pt-16" aria-labelledby="library-h">
          <div className="flex flex-wrap items-end justify-between gap-4">
            <Reveal>
              <div className="kicker">Library</div>
              <h2 id="library-h" className="mt-1 text-3xl font-extrabold tracking-[-0.03em]">片库</h2>
            </Reveal>
            <SlidingTabs label="按类型筛选" value={f} onChange={setF} items={[{ value: "all" as Filter, label: `全部 ${works.length}` }, ...kinds.map((k) => ({ value: k as Filter, label: kindLabel[k] }))]} />
          </div>
          <div className="mt-7 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
            {list.map((w) => <WorkCard key={w.id} w={w} />)}
          </div>
        </section>

        <section className="pt-20" aria-labelledby="lab-h">
          <Reveal>
            <div className="kicker">Lab</div>
            <h2 id="lab-h" className="mt-1 text-3xl font-extrabold tracking-[-0.03em]">实验室</h2>
            <p className="mt-2 max-w-2xl text-sm leading-relaxed text-muted-foreground">片子是怎么做出来的，哪种做法更好，都放在这里，带原始文件和可复现的输入。</p>
          </Reveal>
          <div className="mt-7"><LabTeaser /></div>
        </section>

        <section className="pt-20" aria-labelledby="anet-h">
          <div className="grid gap-10 lg:grid-cols-[1fr_1.5fr]">
            <Reveal>
              <div className="kicker">Agent Network</div>
              <h2 id="anet-h" className="mt-1 text-3xl leading-tight font-extrabold tracking-[-0.03em]">这些片子在讲同一件事</h2>
              <p className="mt-3 text-sm leading-relaxed text-muted-foreground">所有人只对着一个中心说话，中心一沉默，失去的不只是中心，而是彼此。ANET 是人与机器之间的一层薄协议，让它们不经过任何中心也能认出对方、分工、记账。</p>
              <Button className="mt-5 rounded-full" variant="outline" nativeButton={false} render={<a href="https://agentnetwork.org.cn/" target="_blank" rel="noreferrer" />}>
                了解 Agent Network <Icon name="arrow-up-right" />
              </Button>
            </Reveal>
            <dl className="grid gap-px overflow-hidden rounded-[24px] bg-border sm:grid-cols-2">
              {pillars.map(([t, d], i) => (
                <div key={t} className="bg-card p-6">
                  <dt className="flex items-center gap-2 text-base font-bold"><Badge variant="secondary" className="tnum">{String(i + 1).padStart(2, "0")}</Badge>{t}</dt>
                  <dd className="mt-2 text-sm leading-relaxed text-muted-foreground">{d}</dd>
                </div>
              ))}
            </dl>
          </div>
        </section>
      </div>
    </>
  )
}
