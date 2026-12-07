import { TickRows } from "@/components/charts/tick-rows"
import { Icon } from "@/components/icon"
import { LinkButton } from "@/components/link-button"
import { Reveal } from "@/components/motion/reveal"
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion"
import { Badge } from "@/components/ui/badge"
import { Breadcrumb, BreadcrumbItem, BreadcrumbLink, BreadcrumbList, BreadcrumbPage, BreadcrumbSeparator } from "@/components/ui/breadcrumb"
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table"
import { REPO } from "@/data/catalog"
import w from "@/data/we3.json"
import { asset, clock } from "@/lib/format"
import { useLink } from "@/lib/router"

type Shot = { id: string; dur: number; size: string; pic: string; cam: string; snd: string; say: string[][]; cap: string; poster: string | null }
type Scene = { no: number; title: string; place: string; when: string; purpose: string; line: string; start: number; seconds: number; shots: Shot[] }
const scenes = w.scenes as Scene[]
const lines = ["历史", "当下", "未来"]

// What the script takes from published material and what it invents; sources are listed in series/we3/调研.md.
const basis: [string, string][] = [
  ["已公布", "定档 2027 年大年初一；2023 年先导预告里反复出现“历史、当下、未来”，以及周喆直与 MOSS 对峙的画面；先导海报上一座被炸毁的行星发动机和三道浓烟。本片的三线结构、磁带一场和临汾一场由此而来。"],
  ["前作设定", "行星发动机、地下城、550W / MOSS、数字生命卡、门框机器人、外骨骼防护服，以及刘启、韩朵朵、郝晓晞、周喆直、图恒宇这些人物，沿用《流浪地球》《流浪地球2》。"],
  ["本片虚构", "官方没有公布《流浪地球3》的剧情梗概。2078 年的这次危机、“到站”运动、丁零和老何、对讲盒与三百一十七站接力、未来线，都是本片的设想，不代表正片内容。"],
]

function Board({ sc }: { sc: Scene }) {
  let t = sc.start
  return (
    <figure className="mt-4 rounded-[18px] bg-background px-3 pt-4 pb-3 sm:px-5">
      <Table>
        <TableHeader>
          <TableRow><TableHead className="w-14">时间</TableHead><TableHead className="w-48">分镜</TableHead><TableHead>画面与台词</TableHead><TableHead className="hidden w-[30%] md:table-cell">运镜与声音</TableHead></TableRow>
        </TableHeader>
        <TableBody>
          {sc.shots.map((c) => {
            const at = t
            t += c.dur
            return (
              <TableRow key={c.id}>
                <TableCell className="tnum align-top text-muted-foreground">{clock(at)}<br /><span className="text-[11px]">{c.dur} 秒</span></TableCell>
                <TableCell className="align-top">
                  {c.poster ? <img src={asset(c.poster)} alt="" loading="lazy" className="aspect-video w-44 rounded-md object-cover" /> : <div className="aspect-video w-44 rounded-md bg-muted" />}
                </TableCell>
                <TableCell className="align-top whitespace-normal">
                  <p className="mb-1 text-[11.5px] text-muted-foreground"><span className="tnum mr-1.5 font-bold">{c.id}</span>{c.size}</p>
                  {c.cap ? <p className="mb-1"><Badge variant="outline">字幕</Badge> <span className="text-sm font-bold">{c.cap}</span></p> : null}
                  {c.pic ? <p className="text-sm leading-relaxed text-muted-foreground">{c.pic}</p> : null}
                  {c.say.map(([who, line], i) => (
                    <p key={i} className="mt-1 leading-relaxed"><span className="mr-2 text-xs font-bold text-muted-foreground">{who}</span>{line}</p>
                  ))}
                </TableCell>
                <TableCell className="hidden align-top whitespace-normal md:table-cell">
                  <p className="text-[11.5px] leading-relaxed text-muted-foreground"><span className="mr-1.5 font-bold">镜</span>{c.cam}</p>
                  {c.snd ? <p className="mt-1 text-[11.5px] leading-relaxed text-muted-foreground"><span className="mr-1.5 font-bold">声</span>{c.snd}</p> : null}
                </TableCell>
              </TableRow>
            )
          })}
        </TableBody>
      </Table>
      <figcaption className="src-line mt-2.5">series/we3/we3.json · {sc.title}</figcaption>
    </figure>
  )
}

export function We3() {
  const home = useLink("/")
  return (
    <div className="mx-auto max-w-[1240px] px-4 pt-6 sm:px-6">
      <Breadcrumb>
        <BreadcrumbList>
          <BreadcrumbItem><BreadcrumbLink render={<a {...home} />}>片库</BreadcrumbLink></BreadcrumbItem>
          <BreadcrumbSeparator />
          <BreadcrumbItem><BreadcrumbPage>台本 · {w.title}</BreadcrumbPage></BreadcrumbItem>
        </BreadcrumbList>
      </Breadcrumb>

      <header className="relative mt-5 overflow-hidden rounded-[28px] bg-black">
        <img src={asset("media/we3/hero.jpg")} alt="" className="aspect-[16/8] w-full object-cover sm:aspect-[16/6.5]" />
        <div className="hero-scrim absolute inset-0" />
        <div className="absolute inset-x-0 bottom-0 p-6 text-[#F0EFEB] sm:p-10">
          <div className="text-[11px] font-semibold tracking-[.14em] uppercase opacity-80">Pilot screenplay · {w.en}</div>
          <h1 className="mt-2 text-4xl font-extrabold tracking-[-0.03em] sm:text-6xl">{w.title}</h1>
          <p className="mt-2 text-lg font-medium sm:text-xl">{w.tagline}</p>
        </div>
      </header>

      <div className="mt-8 grid gap-10 lg:grid-cols-[1.6fr_1fr]">
        <Reveal>
          <div className="kicker">{w.sub} · 概念稿，尚未拍摄</div>
          <p className="mt-3 text-lg leading-relaxed font-medium">{w.logline}</p>
          <p className="mt-4 text-[15px] leading-relaxed text-muted-foreground">{w.theme}</p>
          <p className="mt-4 text-[15px] leading-relaxed text-muted-foreground">{w.structure}</p>
          <p className="mt-4 text-xs leading-relaxed text-muted-foreground">《流浪地球》系列的世界观、人物与名称归其权利人所有。本页是 ANet 为先导片写的概念台本，不是《流浪地球3》正片的内容。</p>
          <div className="mt-6 flex flex-wrap gap-2">
            <LinkButton variant="outline" className="rounded-full" href={`${REPO}/blob/main/series/we3/剧本.md`} target="_blank" rel="noreferrer">剧本全文 <Icon name="arrow-up-right" /></LinkButton>
            <LinkButton variant="outline" className="rounded-full" href={`${REPO}/blob/main/series/we3/分镜.md`} target="_blank" rel="noreferrer">分镜表 <Icon name="arrow-up-right" /></LinkButton>
            <LinkButton variant="outline" className="rounded-full" href={`${REPO}/blob/main/series/we3/调研.md`} target="_blank" rel="noreferrer">调研与来源 <Icon name="arrow-up-right" /></LinkButton>
          </div>
        </Reveal>
        <dl className="grid h-fit grid-cols-2 gap-px overflow-hidden rounded-[24px] bg-border">
          {[["时长", clock(w.seconds)], ["镜头", String(w.shots)], ["场", String(scenes.length)], ["对白", `${scenes.reduce((n, s) => n + s.shots.reduce((m, c) => m + c.say.reduce((k, x) => k + x[1].length, 0), 0), 0)} 字`]].map(([k, v]) => (
            <div key={k} className="bg-card px-5 py-4">
              <dt className="src-line">{k}</dt>
              <dd className="tnum mt-1 text-2xl font-extrabold tracking-[-0.02em]">{v}</dd>
            </div>
          ))}
        </dl>
      </div>

      <section className="pt-14" aria-labelledby="sc-h">
        <div className="kicker">Storyboard</div>
        <h2 id="sc-h" className="mt-1 text-2xl font-extrabold tracking-[-0.03em]">{scenes.length} 场，逐镜分镜</h2>
        <p className="mt-2 text-sm leading-relaxed text-muted-foreground">点开一场看这一场的全部镜头：分镜图、画面、台词、运镜和声音。分镜图里的人物是原创面孔。</p>
        <div className="mt-6 rounded-[24px] bg-card px-5 py-5 sm:px-7">
          <Accordion>
            {scenes.map((sc) => (
              <AccordionItem key={sc.no} value={String(sc.no)}>
                <AccordionTrigger>
                  <span className="flex min-w-0 flex-1 items-baseline gap-3">
                    <span className="tnum shrink-0 text-xs font-bold text-muted-foreground">{clock(sc.start)}</span>
                    <span className="min-w-0 font-bold tracking-[-0.01em]">{sc.title}</span>
                    <span className="ml-auto flex shrink-0 gap-1.5 pr-2">
                      <Badge variant="secondary">{sc.shots.length} 镜</Badge>
                      <Badge variant="outline">{sc.line}</Badge>
                    </span>
                  </span>
                </AccordionTrigger>
                <AccordionContent>
                  <p className="text-sm leading-relaxed"><span className="src-line mr-2">{sc.place} · {sc.when}</span></p>
                  <p className="mt-1.5 text-sm leading-relaxed text-muted-foreground">{sc.purpose}</p>
                  <Board sc={sc} />
                </AccordionContent>
              </AccordionItem>
            ))}
          </Accordion>
        </div>
      </section>

      <section className="grid gap-5 pt-14 lg:grid-cols-2" aria-label="人物、结构与依据">
        <figure className="rounded-[24px] bg-card px-4 pt-6 pb-5 sm:px-7 sm:pt-7">
          <h3 className="text-[16.5px] font-bold tracking-[-0.02em]">人物</h3>
          <p className="mt-[3px] mb-3.5 text-[11.5px] text-muted-foreground">{w.cast.length} 人 · 前作人物与本片原创分开标注</p>
          <Table>
            <TableHeader><TableRow><TableHead>人物</TableHead><TableHead>身份</TableHead><TableHead>怎么说话</TableHead></TableRow></TableHeader>
            <TableBody>
              {w.cast.map((c) => (
                <TableRow key={c.name}>
                  <TableCell className="align-top font-bold whitespace-nowrap">{c.name}<br /><Badge variant={c.canon ? "secondary" : "outline"} className="mt-1">{c.canon ? "前作" : "原创"}</Badge></TableCell>
                  <TableCell className="align-top whitespace-normal text-muted-foreground">{c.role}</TableCell>
                  <TableCell className="align-top whitespace-normal">{c.voice}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <figcaption className="src-line mt-2.5">series/we3/we3.json · cast</figcaption>
        </figure>
        <div className="grid h-fit gap-5">
          <TickRows rows={lines.map((k) => ({ name: k, value: scenes.filter((s) => s.line === k).reduce((n, s) => n + s.seconds, 0) }))} per={30} format={(v) => clock(v)}
            title="三条线各占多少" sub="一格 = 30 秒 · 未来线只在首尾出现" source="Tick Rows · series/we3/we3.json" legend="ONE TICK = 30 SECONDS · DOT MARKS EVERY FIFTH" />
          <div className="rounded-[24px] bg-card p-6 sm:p-7">
            <h3 className="text-[16.5px] font-bold tracking-[-0.02em]">哪些有依据，哪些是设想</h3>
            <dl className="mt-4 space-y-3">
              {basis.map(([k, v]) => (
                <div key={k} className="flex gap-3 text-sm leading-relaxed"><Badge variant="secondary" className="h-fit shrink-0">{k}</Badge><span>{v}</span></div>
              ))}
            </dl>
          </div>
        </div>
      </section>
    </div>
  )
}
