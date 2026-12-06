import { useState } from "react"
import { TickRows } from "@/components/charts/tick-rows"
import { Icon } from "@/components/icon"
import { LinkButton } from "@/components/link-button"
import { Reveal } from "@/components/motion/reveal"
import { SlidingTabs } from "@/components/motion/sliding-tabs"
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion"
import { Badge } from "@/components/ui/badge"
import { Breadcrumb, BreadcrumbItem, BreadcrumbLink, BreadcrumbList, BreadcrumbPage, BreadcrumbSeparator } from "@/components/ui/breadcrumb"
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table"
import { REPO, works } from "@/data/catalog"
import x from "@/data/xinghuo.json"
import { asset, clock } from "@/lib/format"
import { useLink } from "@/lib/router"

type Ep = (typeof x.episodes)[number]
type Shot = { id: string; dur: number; name?: string; poster: string; moves?: string[]; lines: string[][] }
const shot = x.shot as Record<string, { seconds: number; shots: Shot[] }>
const filmed = works.find((w) => w.id === "xinghuo")?.episodes?.map((e) => e.n) ?? []

function Row({ k, children }: { k: string; children: React.ReactNode }) {
  return (
    <div className="grid gap-1 sm:grid-cols-[5.5rem_1fr] sm:gap-4">
      <dt className="src-line pt-0.5">{k}</dt>
      <dd className="text-sm leading-relaxed">{children}</dd>
    </div>
  )
}

function Screenplay({ n }: { n: number }) {
  const s = shot[String(n)]
  let t = 0
  return (
    <figure className="mt-5 rounded-[18px] bg-background px-3 pt-4 pb-3 sm:px-5">
      <h4 className="text-[15px] font-bold tracking-[-0.02em]">分镜台词本</h4>
      <p className="mt-[3px] mb-2 text-[11.5px] text-muted-foreground">{s.shots.length} 镜 · 素材 {clock(s.seconds)} · 一镜一张分镜稿，以它为首帧生成 · 成片按台词修剪</p>
      <Table>
        <TableHeader>
          <TableRow><TableHead className="w-14">时间</TableHead><TableHead className="w-40">分镜</TableHead><TableHead>台词</TableHead><TableHead className="hidden w-[38%] md:table-cell">镜头与运镜</TableHead></TableRow>
        </TableHeader>
        <TableBody>
          {s.shots.map((c) => {
            const at = t
            t += c.dur
            return (
              <TableRow key={c.id}>
                <TableCell className="tnum align-top text-muted-foreground">{clock(at)}</TableCell>
                <TableCell className="align-top"><img src={asset(c.poster)} alt="" loading="lazy" className="aspect-video w-36 rounded-md object-cover" /></TableCell>
                <TableCell className="align-top whitespace-normal">
                  {c.name ? <p className="mb-1 text-[11.5px] text-muted-foreground"><span className="tnum mr-1.5 font-bold">{c.id.slice(1)}</span>{c.name}</p> : null}
                  {c.lines.length ? c.lines.map(([who, line], i) => (
                    <p key={i} className="leading-relaxed"><span className="mr-2 text-xs font-bold text-muted-foreground">{who}</span>{line}</p>
                  )) : <span className="text-xs text-muted-foreground">无对白</span>}
                </TableCell>
                <TableCell className="hidden align-top whitespace-normal md:table-cell">
                  {(c.moves ?? []).map((m: string, i: number) => (
                    <p key={i} className="text-[11.5px] leading-relaxed text-muted-foreground"><span className="tnum mr-1.5 font-bold">{i + 1}</span>{m}</p>
                  ))}
                </TableCell>
              </TableRow>
            )
          })}
        </TableBody>
      </Table>
      <figcaption className="src-line mt-2.5">series/xinghuo/ep{String(n).padStart(2, "0")}.json</figcaption>
    </figure>
  )
}

function Episode({ e }: { e: Ep }) {
  const watch = useLink("/watch/xinghuo")
  const has = String(e.no) in shot
  return (
    <AccordionItem value={String(e.no)}>
      <AccordionTrigger>
        <span className="flex min-w-0 flex-1 items-baseline gap-3">
          <span className="tnum shrink-0 text-xs font-bold text-muted-foreground">{String(e.no).padStart(2, "0")}</span>
          <span className="min-w-0 font-bold tracking-[-0.01em]">{e.title}</span>
          <span className="ml-auto flex shrink-0 gap-1.5 pr-2">
            {filmed.includes(e.no) ? <Badge>已出片</Badge> : has ? <Badge variant="secondary">已分镜</Badge> : null}
            <Badge variant="outline">{e.cliff_type}</Badge>
          </span>
        </span>
      </AccordionTrigger>
      <AccordionContent>
        <dl className="space-y-3 pb-2">
          <Row k="一句话">{e.logline}</Row>
          <Row k="开场 5 秒">{e.hook}</Row>
          <Row k="主线推进">
            <ol className="space-y-1">
              {e.beats.split("→").map((b, i) => <li key={i} className="flex gap-2"><span className="tnum text-xs font-bold text-muted-foreground">{i + 1}</span><span>{b.trim()}</span></li>)}
            </ol>
          </Row>
          <Row k="打戏">{e.fight}</Row>
          <Row k="集尾钩子"><strong className="font-bold">{e.cliff}</strong></Row>
        </dl>
        {filmed.includes(e.no) ? <LinkButton className="mt-3 rounded-full" size="sm" {...watch}><Icon name="play" size={14} /> 看这一集</LinkButton> : null}
        {has ? <Screenplay n={e.no} /> : null}
      </AccordionContent>
    </AccordionItem>
  )
}

export function Script() {
  const home = useLink("/")
  const [act, setAct] = useState("1")
  const a = x.acts.find((v) => String(v.no) === act)!
  const eps = x.episodes.filter((e) => e.no >= a.range[0] && e.no <= a.range[1])
  const kinds = ["反转", "危机", "误会"]
  return (
    <div className="mx-auto max-w-[1240px] px-4 pt-6 sm:px-6">
      <Breadcrumb>
        <BreadcrumbList>
          <BreadcrumbItem><BreadcrumbLink render={<a {...home} />}>片库</BreadcrumbLink></BreadcrumbItem>
          <BreadcrumbSeparator />
          <BreadcrumbItem><BreadcrumbPage>剧本 · {x.title}</BreadcrumbPage></BreadcrumbItem>
        </BreadcrumbList>
      </Breadcrumb>

      <header className="relative mt-5 overflow-hidden rounded-[28px] bg-black">
        <img src={asset("media/xinghuo/hero.jpg")} alt="" className="aspect-[16/8] w-full object-cover sm:aspect-[16/6.5]" />
        <div className="hero-scrim absolute inset-0" />
        <div className="absolute inset-x-0 bottom-0 p-6 text-[#F0EFEB] sm:p-10">
          <div className="text-[11px] font-semibold tracking-[.14em] uppercase opacity-80">Screenplay · {x.en}</div>
          <h1 className="mt-2 text-4xl font-extrabold tracking-[-0.03em] sm:text-6xl">{x.title}</h1>
          <p className="mt-2 text-lg font-medium sm:text-xl">{x.tagline}</p>
        </div>
      </header>

      <div className="mt-8 grid gap-10 lg:grid-cols-[1.6fr_1fr]">
        <Reveal>
          <div className="kicker">{x.format}</div>
          <p className="mt-3 text-lg leading-relaxed font-medium">{x.logline}</p>
          <p className="mt-4 text-[15px] leading-relaxed text-muted-foreground">{x.theme}</p>
          <p className="mt-4 text-xs leading-relaxed text-muted-foreground">同人作品。《流浪地球》《战锤 40K》《星际争霸》的世界观与名称归各自权利人所有；人物与情节为原创，与权利方无关。{x.writers}</p>
          <div className="mt-6 flex flex-wrap gap-2">
            <LinkButton variant="outline" className="rounded-full" href={`${REPO}/tree/main/series/xinghuo`} target="_blank" rel="noreferrer">剧本源文件 <Icon name="arrow-up-right" /></LinkButton>
          </div>
        </Reveal>
        <dl className="grid h-fit grid-cols-2 gap-px overflow-hidden rounded-[24px] bg-border">
          {[["集数", "60"], ["单集", "3:30"], ["幕", "5"], ["已分镜", `${Object.keys(shot).length} 集`]].map(([k, v]) => (
            <div key={k} className="bg-card px-5 py-4">
              <dt className="src-line">{k}</dt>
              <dd className="tnum mt-1 text-2xl font-extrabold tracking-[-0.02em]">{v}</dd>
            </div>
          ))}
        </dl>
      </div>

      <section className="pt-14" aria-labelledby="eps-h">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <div className="kicker">Episodes</div>
            <h2 id="eps-h" className="mt-1 text-2xl font-extrabold tracking-[-0.03em]">六十集，五幕</h2>
          </div>
          <SlidingTabs label="选择一幕" value={act} onChange={setAct} items={x.acts.map((v) => ({ value: String(v.no), label: `第${"一二三四五"[v.no - 1]}幕` }))} />
        </div>
        <div key={act} className="route-enter mt-6 rounded-[24px] bg-card px-5 py-5 sm:px-7">
          <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
            <h3 className="text-xl font-bold tracking-[-0.02em]">{a.title}</h3>
            <span className="tnum text-xs font-medium text-muted-foreground">第 {a.range[0]} 至 {a.range[1]} 集</span>
          </div>
          <p className="mt-2 text-sm leading-relaxed text-muted-foreground"><span className="src-line mr-2">幕末反转</span>{a.turn}</p>
          <Accordion className="mt-3">
            {eps.map((e) => <Episode key={e.no} e={e} />)}
          </Accordion>
        </div>
      </section>

      <section className="grid gap-5 pt-14 lg:grid-cols-2" aria-label="人物与节奏">
        <figure className="rounded-[24px] bg-card px-4 pt-6 pb-5 sm:px-7 sm:pt-7">
          <h3 className="text-[16.5px] font-bold tracking-[-0.02em]">遮住名字也认得出是谁</h3>
          <p className="mt-[3px] mb-3.5 text-[11.5px] text-muted-foreground">{x.cast.length} 个主要角色 · 每人一张语言指纹</p>
          <Table>
            <TableHeader><TableRow><TableHead>角色</TableHead><TableHead>身份</TableHead><TableHead>怎么说话</TableHead></TableRow></TableHeader>
            <TableBody>
              {x.cast.map((c) => (
                <TableRow key={c.name}>
                  <TableCell className="font-bold whitespace-nowrap">{c.name}</TableCell>
                  <TableCell className="whitespace-normal text-muted-foreground">{c.role}</TableCell>
                  <TableCell className="whitespace-normal">{c.voice}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <figcaption className="src-line mt-2.5">series/xinghuo/outline.json · cast</figcaption>
        </figure>
        <div className="grid h-fit gap-5">
          <TickRows rows={kinds.map((k) => ({ name: k, value: x.episodes.filter((e) => e.cliff_type === k).length }))} per={1} format={(v) => `${v} 集`}
            title="集尾钩子三种轮着用" sub="一格 = 一集 · 相邻两集不用同一种" source="Tick Rows · series/xinghuo/outline.json" legend="ONE TICK = ONE EPISODE · DOT MARKS EVERY FIFTH" />
          <div className="rounded-[24px] bg-card p-6 sm:p-7">
            <h3 className="text-[16.5px] font-bold tracking-[-0.02em]">写每一集守的六条</h3>
            <ol className="mt-4 space-y-2.5">
              {x.rules.map((r, i) => (
                <li key={r} className="flex gap-3 text-sm leading-relaxed"><Badge variant="secondary" className="tnum h-fit">{String(i + 1).padStart(2, "0")}</Badge><span>{r}</span></li>
              ))}
            </ol>
          </div>
        </div>
      </section>
    </div>
  )
}
