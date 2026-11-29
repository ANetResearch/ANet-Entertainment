import { useState } from "react"
import { TickRows } from "@/components/charts/tick-rows"
import { Icon } from "@/components/icon"
import { Reveal } from "@/components/motion/reveal"
import { TextSwap } from "@/components/motion/text-swap"
import { Player } from "@/components/player"
import { Badge } from "@/components/ui/badge"
import { Breadcrumb, BreadcrumbItem, BreadcrumbLink, BreadcrumbList, BreadcrumbPage, BreadcrumbSeparator } from "@/components/ui/breadcrumb"
import { Button } from "@/components/ui/button"
import { Dialog, DialogContent, DialogTitle, DialogTrigger } from "@/components/ui/dialog"
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table"
import { WorkCard } from "@/components/work-card"
import { kindLabel, releaseFile, releasePage, works, type Work } from "@/data/catalog"
import { asset, clock } from "@/lib/format"
import { useLink } from "@/lib/router"
import { cn } from "@/lib/utils"

function Crumbs({ title }: { title: string }) {
  const home = useLink("/")
  return (
    <Breadcrumb>
      <BreadcrumbList>
        <BreadcrumbItem><BreadcrumbLink render={<a {...home} />}>片库</BreadcrumbLink></BreadcrumbItem>
        <BreadcrumbSeparator />
        <BreadcrumbItem><BreadcrumbPage>{title}</BreadcrumbPage></BreadcrumbItem>
      </BreadcrumbList>
    </Breadcrumb>
  )
}

function Episodes({ w, n, onPick }: { w: Work; n: number; onPick: (n: number) => void }) {
  return (
    <section className="pt-14" aria-labelledby="eps-h">
      <div className="kicker">Episodes</div>
      <h2 id="eps-h" className="mt-1 text-2xl font-extrabold tracking-[-0.03em]">分集</h2>
      <ol className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
        {w.episodes!.map((e) => (
          <li key={e.n}>
            <button type="button" onClick={() => { onPick(e.n); scrollTo({ top: 0, behavior: "smooth" }) }} aria-current={e.n === n ? "true" : undefined}
              className={cn("group block w-full cursor-pointer rounded-[20px] bg-card text-left outline-none focus-visible:ring-2 focus-visible:ring-ring", e.n === n && "ring-2 ring-foreground")}>
              <div className="relative aspect-video overflow-hidden rounded-t-[20px] bg-black">
                <img src={asset(e.poster)} alt="" loading="lazy" className="media-zoom size-full object-cover" />
                <span className="tnum absolute right-2.5 bottom-2.5 rounded-full bg-[#141412]/75 px-2 py-0.5 text-[11px] font-medium text-[#F0EFEB]">{clock(e.seconds)}</span>
                {e.n === n ? <Badge className="absolute top-2.5 left-2.5">正在播放</Badge> : null}
              </div>
              <div className="px-4 pt-3.5 pb-4">
                <div className="flex items-baseline gap-2">
                  <span className="tnum text-xs font-bold text-muted-foreground">{String(e.n).padStart(2, "0")}</span>
                  <span className="text-base font-bold tracking-[-0.01em]">{e.title}</span>
                </div>
                <p className="mt-1 text-xs font-medium text-muted-foreground">{e.concept}</p>
                <p className="mt-2 line-clamp-2 text-[13px] leading-relaxed text-muted-foreground">{e.logline}</p>
              </div>
            </button>
          </li>
        ))}
      </ol>
    </section>
  )
}

function Versions({ w }: { w: Work }) {
  return (
    <figure className="h-fit rounded-[24px] bg-card px-4 pt-6 pb-5 sm:px-7 sm:pt-7">
      <h3 className="text-[16.5px] font-bold tracking-[-0.02em]">三个版本都留着</h3>
      <p className="mt-[3px] mb-3.5 text-[11.5px] text-muted-foreground">原画质文件 · 1344×768 · 点文件名下载</p>
      <Table>
        <TableHeader>
          <TableRow><TableHead>版本</TableHead><TableHead>说明</TableHead><TableHead className="text-right">大小</TableHead></TableRow>
        </TableHeader>
        <TableBody>
          {w.versions!.map((v, i) => (
            <TableRow key={v.tag}>
              <TableCell className={cn("whitespace-nowrap", i === 0 && "font-bold")}>
                <a className="inline-flex items-center gap-1.5 hover:underline" href={releaseFile(v.tag, v.file)}><Icon name="download" size={14} />{v.label}</a>
              </TableCell>
              <TableCell className="whitespace-normal text-muted-foreground">{v.note}</TableCell>
              <TableCell className="tnum text-right">{v.size_mb} MB</TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>
      <figcaption className="src-line mt-2.5">GitHub Releases · {w.versions!.map((v) => v.tag).join(" · ")}</figcaption>
    </figure>
  )
}

function Stills({ w }: { w: Work }) {
  return (
    <section className="pt-14" aria-labelledby="stills-h">
      <div className="kicker">Stills</div>
      <h2 id="stills-h" className="mt-1 text-2xl font-extrabold tracking-[-0.03em]">分镜</h2>
      <div className="mt-6 grid grid-cols-2 gap-3 md:grid-cols-3">
        {w.stills!.map((s, i) => (
          <Dialog key={s}>
            <DialogTrigger render={<button type="button" aria-label={`查看分镜 ${i + 1}`} className="group block cursor-zoom-in overflow-hidden rounded-[18px] bg-black outline-none focus-visible:ring-2 focus-visible:ring-ring" />}>
              <img src={asset(s)} alt="" loading="lazy" className="media-zoom aspect-video size-full object-cover" />
            </DialogTrigger>
            <DialogContent className="max-w-[min(1100px,94vw)] overflow-hidden border-0 bg-black p-0 sm:max-w-[min(1100px,94vw)]">
              <DialogTitle className="sr-only">《{w.title}》分镜 {i + 1}</DialogTitle>
              <img src={asset(s)} alt={`《${w.title}》分镜 ${i + 1}`} className="w-full" />
            </DialogContent>
          </Dialog>
        ))}
      </div>
    </section>
  )
}

export function Watch({ id }: { id: string }) {
  const w = works.find((x) => x.id === id)!
  const [n, setN] = useState(1)
  const ep = w.episodes?.find((e) => e.n === n)
  const src = ep ? ep.src : w.src!
  const download = ep ? ep.src : w.versions ? releaseFile(w.versions[0].tag, w.versions[0].file) : w.src
  const others = works.filter((x) => x.id !== w.id)
  return (
    <div className="mx-auto max-w-[1240px] px-4 pt-6 sm:px-6">
      <Crumbs title={w.title} />
      <div className="mt-5">
        <Player key={w.id} src={src} poster={ep ? ep.poster : (w.hero ?? w.poster)} subtitles={ep ? ep.subtitles : w.subtitles} title={ep ? `${w.title} 第 ${ep.n} 集` : w.title} download={download} />
      </div>
      <div className="mt-8 grid gap-10 lg:grid-cols-[1.6fr_1fr]">
        <Reveal>
          <div className="kicker">{kindLabel[w.kind]} · {w.year} · {w.en}</div>
          <h1 className="mt-2 text-4xl font-extrabold tracking-[-0.03em] sm:text-5xl">
            {w.title}
            {ep ? <span className="ml-3 text-2xl font-bold text-muted-foreground sm:text-3xl"><span className="tnum">{String(ep.n).padStart(2, "0")}</span> <TextSwap text={ep.title} /></span> : null}
          </h1>
          <p className="mt-3 text-lg font-medium">{ep ? ep.logline : w.tagline}</p>
          <div className="mt-5 space-y-3 text-[15px] leading-relaxed text-muted-foreground">
            {ep ? <p>本集概念：{ep.concept}。</p> : null}
            {w.synopsis.map((p) => <p key={p}>{p}</p>)}
          </div>
          <div className="mt-6 flex flex-wrap gap-2">
            {download ? (
              <Button className="rounded-full" nativeButton={false} render={<a href={download} />}><Icon name="download" /> 下载{ep ? "本集" : "原画质"}</Button>
            ) : null}
            {w.links.map((l) => (
              <Button key={l.url} variant="outline" className="rounded-full" nativeButton={false} render={<a href={l.url} target="_blank" rel="noreferrer" />}>{l.label} <Icon name="arrow-up-right" /></Button>
            ))}
          </div>
          {w.srcNote ? <p className="mt-4 text-xs text-muted-foreground">{w.srcNote}</p> : null}
        </Reveal>
        <dl className="grid h-fit grid-cols-2 gap-px overflow-hidden rounded-[24px] bg-border">
          {[["时长", ep ? clock(ep.seconds) : w.episodes ? `${Math.round(w.seconds / 60)} 分钟` : clock(w.seconds)], ["画幅", w.aspect], ...(ep ? [["本集镜头", String(ep.shots)], ["字幕", ep.subtitles ? "中文" : "无"]] : w.facts)].map(([k, v]) => (
            <div key={k} className="bg-card px-5 py-4">
              <dt className="src-line">{k}</dt>
              <dd className="tnum mt-1 text-2xl font-extrabold tracking-[-0.02em]">{v}</dd>
            </div>
          ))}
        </dl>
      </div>

      {w.episodes ? <Episodes w={w} n={n} onPick={setN} /> : null}

      {w.acts && w.versions ? (
        <section className="grid gap-5 pt-14 lg:grid-cols-2" aria-label="结构与版本">
          <TickRows rows={w.acts.map((a) => ({ name: a.name.split(" · ")[1] ?? a.name, value: a.seconds, note: `${a.shots} 个镜头` }))} per={5} format={(v) => clock(v)}
            title="最重的两幕压在中段" sub={`一格 = 5 秒 · ${w.acts.length} 段 · 分镜脚本时长合计 ${clock(w.acts.reduce((s, a) => s + a.seconds, 0))}`} source={`Tick Rows · 《${w.title}》分镜脚本 series/ep14.json`}
            legend="ONE TICK = FIVE SECONDS · DOT MARKS EVERY FIFTH" />
          <Versions w={w} />
        </section>
      ) : null}

      {w.stills ? <Stills w={w} /> : null}

      <section className="pt-16" aria-labelledby="more-h">
        <div className="kicker">More</div>
        <h2 id="more-h" className="mt-1 text-2xl font-extrabold tracking-[-0.03em]">接着看</h2>
        <div className="mt-6 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">{others.map((x) => <WorkCard key={x.id} w={x} />)}</div>
        {w.versions ? <p className="mt-6 text-xs text-muted-foreground">全部发布：<a className="underline underline-offset-2" href={releasePage(w.versions[0].tag)}>{w.versions[0].tag}</a></p> : null}
      </section>
    </div>
  )
}
