import { useState } from "react"
import { DumbbellQueue } from "@/components/charts/dumbbell-queue"
import { PairedRungs } from "@/components/charts/paired-rungs"
import { CompareViewer } from "@/components/compare-viewer"
import { Icon } from "@/components/icon"
import { Reveal } from "@/components/motion/reveal"
import { SlidingTabs } from "@/components/motion/sliding-tabs"
import { TextSwap } from "@/components/motion/text-swap"
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion"
import { Badge } from "@/components/ui/badge"
import { Breadcrumb, BreadcrumbItem, BreadcrumbLink, BreadcrumbList, BreadcrumbPage, BreadcrumbSeparator } from "@/components/ui/breadcrumb"
import { Button } from "@/components/ui/button"
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table"
import { lab, REPO } from "@/data/catalog"
import { pct } from "@/lib/format"
import { useLink } from "@/lib/router"

const focus: Record<string, [number, number]> = { s05: [0.53, 0.27], s41: [0.56, 0.3], s51: [0.36, 0.36], s56: [0.56, 0.3], s68: [0.5, 0.42], s80: [0.3, 0.28] }
const S = lab.shots
const gains = S.map((s) => pct(s.int8.lap_var, s.u24.lap_var))
const avg = Math.round(gains.reduce((a, b) => a + b, 0) / gains.length)
const big = gains.filter((g) => g >= 40).length
const cost = S.reduce((a, s) => a + s.u24.cost, 0)

function Stat({ k, a, b, unit, better }: { k: string; a: number; b: number; unit: string; better?: "up" | "down" | null }) {
  const d = pct(a, b)
  return (
    <div className="bg-card px-5 py-4">
      <dt className="src-line">{k}</dt>
      <dd className="mt-1.5 flex items-baseline gap-2">
        <span className="tnum text-sm text-muted-foreground"><TextSwap text={a.toLocaleString("en-US")} /></span>
        <Icon name="arrow-right" size={13} className="translate-y-0.5 text-muted-foreground" />
        <span className="tnum text-2xl font-extrabold tracking-[-0.02em]"><TextSwap text={b.toLocaleString("en-US")} /></span>
        <span className="text-xs text-muted-foreground">{unit}</span>
      </dd>
      <dd className="tnum mt-1 text-xs font-semibold text-muted-foreground">
        <TextSwap text={`${d > 0 ? "+" : ""}${d}%`} />{better === null ? "" : (better === "up" ? d > 0 : d < 0) ? " · U24 占优" : d === 0 ? " · 持平" : " · INT8 占优"}
      </dd>
    </div>
  )
}

export function Lab() {
  const home = useLink("/")
  const [id, setId] = useState(S[0].id)
  const s = S.find((x) => x.id === id)!
  const m = (k: "int8" | "u24") => `media/lab/zm_u24/${id}_${k}`
  return (
    <div className="mx-auto max-w-[1240px] px-4 pt-6 sm:px-6">
      <Breadcrumb>
        <BreadcrumbList>
          <BreadcrumbItem><BreadcrumbLink render={<a {...home} />}>首页</BreadcrumbLink></BreadcrumbItem>
          <BreadcrumbSeparator />
          <BreadcrumbItem>实验室</BreadcrumbItem>
          <BreadcrumbSeparator />
          <BreadcrumbItem><BreadcrumbPage>INT8 对 U24</BreadcrumbPage></BreadcrumbItem>
        </BreadcrumbList>
      </Breadcrumb>

      <Reveal as="header" className="mt-8 max-w-3xl">
        <div className="kicker">实验 01 · 画质 · 2026 年 11 月</div>
        <h1 className="mt-2 text-4xl leading-[1.08] font-extrabold tracking-[-0.035em] sm:text-6xl">同一份输入，只换工作流</h1>
        <p className="mt-4 text-base leading-relaxed text-muted-foreground sm:text-lg">
          《未熄》里的画面看着发糊。我们从片中挑了 6 个有人物、有动作的镜头，把提示词、随机种子、时长、分辨率和参考图原样再提交一次，只把工作流从 <b className="font-semibold text-foreground">INT8</b> 换成 <b className="font-semibold text-foreground">U24</b>。前者在 AutoDL 上叫“{lab.a.full}”，后者叫“{lab.b.full}”。
        </p>
      </Reveal>

      <dl className="mt-8 grid grid-cols-2 gap-px overflow-hidden rounded-[24px] bg-border lg:grid-cols-4">
        {[[`+${avg}%`, "平均清晰度提升", "拉普拉斯方差，6 个镜头的均值"], [`${gains.filter((g) => g > 0).length} / ${S.length}`, "U24 更锐的镜头", `其中 ${big} 个提升不低于 40%`], ["1344×768", "两边输出规格相同", "24 帧，H.264；糊不是分辨率造成的"], ["¥0.05 / 秒", "两边价格相同", `本次 6 条共 ¥${cost.toFixed(2)}`]].map(([v, k, d]) => (
          <div key={k} className="bg-card px-6 py-5">
            <dd className="tnum text-3xl font-extrabold tracking-[-0.03em] sm:text-4xl">{v}</dd>
            <dt className="mt-1.5 text-sm font-semibold">{k}</dt>
            <dd className="mt-0.5 text-xs leading-relaxed text-muted-foreground">{d}</dd>
          </div>
        ))}
      </dl>

      <section className="pt-12" aria-labelledby="viewer-h">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <div className="kicker">Side by side</div>
            <h2 id="viewer-h" className="mt-1 text-2xl font-extrabold tracking-[-0.03em]">自己看</h2>
          </div>
          <SlidingTabs label="选择镜头" value={id} onChange={setId} items={S.map((x) => ({ value: x.id, label: x.id.toUpperCase() }))} />
        </div>
        <p className="mt-3 min-h-10 max-w-3xl text-sm leading-relaxed text-muted-foreground">
          <Badge variant="secondary" className="tnum mr-2 align-middle">{s.seconds} 秒 · {s.images} 张输入图</Badge>
          <TextSwap text={s.what + "。"} />
        </p>
        <div className="mt-4">
          <CompareViewer a={{ src: m("int8") + ".mp4", poster: m("int8") + ".jpg" }} b={{ src: m("u24") + ".mp4", poster: m("u24") + ".jpg" }} labelA="INT8" labelB="U24" focus={focus[id]} />
        </div>
        <dl className="mt-6 grid grid-cols-2 gap-px overflow-hidden rounded-[24px] bg-border lg:grid-cols-4">
          <Stat k="清晰度 · 拉普拉斯方差" a={Math.round(s.int8.lap_var)} b={Math.round(s.u24.lap_var)} unit="" better="up" />
          <Stat k="高频能量占比" a={Number(s.int8.hf_share_pct.toFixed(1))} b={Number(s.u24.hf_share_pct.toFixed(1))} unit="%" better="up" />
          <Stat k="视频码率" a={s.int8.v_kbps} b={s.u24.v_kbps} unit="kb/s" better={null} />
          <Stat k="生成耗时" a={s.int8.gen_seconds} b={s.u24.gen_seconds} unit="秒" better="down" />
        </dl>
        <p className="mt-3 text-xs leading-relaxed text-muted-foreground">
          <span className="tnum">种子 {s.seed} · 提示词 {s.prompt_chars.toLocaleString("en-US")} 字符 · 请求体 SHA-256 {s.request_sha256.slice(0, 16)}…</span>　同一个种子在两个工作流上不会出同一个画面，构图只是接近。
        </p>
      </section>

      <section className="grid gap-5 pt-14 lg:grid-cols-2" aria-label="指标">
        <DumbbellQueue rows={S.map((x) => ({ name: x.id.toUpperCase(), was: Math.round(x.int8.lap_var), now: Math.round(x.u24.lap_var) }))} unit="" bead={10} min={0} max={450}
          title={`六个镜头全部更锐，${big} 个涨了四成以上`} sub="空心 = INT8 · 实心 = U24 · 一颗珠子 = 10 点拉普拉斯方差 · 每秒取 4 帧灰度帧，取中位数"
          source="Dumbbell Queue · tools/ab_measure.py · lab/zm_u24/metrics.json" axisLeft="拉普拉斯方差" axisRight="更锐 →" legend="ONE BEAD = TEN POINTS GAINED · HOLLOW = INT8 · INK = U24" />
        <PairedRungs rows={S.map((x) => ({ name: x.id.toUpperCase(), was: x.int8.v_kbps, now: x.u24.v_kbps }))} rung={500} unit="kb/s"
          title="INT8 的码率卡在 8000 上下，U24 最高给到 12000" sub="浅 = INT8 · 深 = U24 · 一档 = 500 kb/s · 输出文件的视频码率"
          source="Paired Rungs · ffmpeg 流信息 · lab/zm_u24/metrics.json" legend="FAINT = INT8 · INK = U24 · ONE RUNG = 500 KB/S" />
      </section>

      <section className="pt-5" aria-label="明细表">
        <figure className="rounded-[24px] bg-card px-4 pt-6 pb-5 sm:px-7 sm:pt-7">
          <h3 className="text-[16.5px] font-bold tracking-[-0.02em]">大幅运动的镜头提升最小</h3>
          <p className="mt-[3px] mb-3.5 text-[11.5px] text-muted-foreground">每行一个镜头 · INT8 → U24 · 粗体是该项更好的一边 · S56 奔跑、S68 传递，运动模糊占主导</p>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>镜头</TableHead><TableHead className="min-w-56">内容</TableHead><TableHead className="text-right">清晰度</TableHead><TableHead className="text-right">变化</TableHead>
                <TableHead className="text-right">高频占比 %</TableHead><TableHead className="text-right">码率 kb/s</TableHead><TableHead className="text-right">耗时 秒</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {S.map((x, i) => (
                <TableRow key={x.id} data-state={x.id === id ? "selected" : undefined} className="cursor-pointer" onClick={() => { setId(x.id); document.getElementById("viewer-h")?.scrollIntoView({ behavior: "smooth", block: "start" }) }}>
                  <TableCell className="font-bold">{x.id.toUpperCase()}</TableCell>
                  <TableCell className="max-w-xs truncate text-muted-foreground">{x.what}</TableCell>
                  <TableCell className="tnum text-right">{Math.round(x.int8.lap_var)} → <b>{Math.round(x.u24.lap_var)}</b></TableCell>
                  <TableCell className="tnum text-right font-bold">+{gains[i]}%</TableCell>
                  <TableCell className="tnum text-right">{x.int8.hf_share_pct.toFixed(1)} → <b>{x.u24.hf_share_pct.toFixed(1)}</b></TableCell>
                  <TableCell className="tnum text-right">{x.int8.v_kbps.toLocaleString("en-US")} → {x.u24.v_kbps.toLocaleString("en-US")}</TableCell>
                  <TableCell className="tnum text-right">{x.int8.gen_seconds <= x.u24.gen_seconds ? <b>{x.int8.gen_seconds}</b> : x.int8.gen_seconds} → {x.u24.gen_seconds < x.int8.gen_seconds ? <b>{x.u24.gen_seconds}</b> : x.u24.gen_seconds}</TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
          <figcaption className="src-line mt-2.5">点一行切换上方的镜头 · 数据 lab/zm_u24/metrics.json · 2026-11-27 生成</figcaption>
        </figure>
      </section>

      <section className="grid gap-10 pt-14 lg:grid-cols-[1fr_1.2fr]" aria-labelledby="read-h">
        <div>
          <div className="kicker">Reading</div>
          <h2 id="read-h" className="mt-1 text-2xl font-extrabold tracking-[-0.03em]">怎么读这组结果</h2>
          <p className="mt-3 text-sm leading-relaxed text-muted-foreground">
            放大到像素看，U24 保留了发丝、皮肤纹理和衣料织纹，INT8 那条被抹平了。两个工作流的名字分别标着“INT8”和“升级画质”，差别最可能来自模型权重的量化；这一点是推断，没有办法从外部验证。
          </p>
          <div className="mt-5 flex flex-wrap gap-2">
            <Button className="rounded-full" nativeButton={false} render={<a href={`${REPO}/tree/main/lab/zm_u24`} target="_blank" rel="noreferrer" />}><Icon name="github" /> 原始文件与请求记录</Button>
            <Button variant="outline" className="rounded-full" nativeButton={false} render={<a href={`${REPO}/blob/main/tools/ab_workflow.py`} target="_blank" rel="noreferrer" />}>复现脚本 <Icon name="arrow-up-right" /></Button>
          </div>
        </div>
        <Accordion defaultValue={["same"]} className="rounded-[24px] bg-card px-6 py-2">
          <AccordionItem value="same">
            <AccordionTrigger>“输入相同”具体指什么</AccordionTrigger>
            <AccordionContent>提示词全文、随机种子、时长、分辨率（768p 横）、参考图的张数、顺序和 JPEG 字节都相同，两次请求读的是同一份缓存文件。每条的完整请求内容和请求体的 SHA-256 都记在仓库里，原任务号一并保留。</AccordionContent>
          </AccordionItem>
          <AccordionItem value="metric">
            <AccordionTrigger>清晰度是怎么量的</AccordionTrigger>
            <AccordionContent>每秒取 4 帧，转成灰度，算拉普拉斯算子响应的方差，再对整条视频取中位数；高频能量占比是频谱里高于四分之一奈奎斯特频率的那部分能量。两者都只反映“画面里有多少细节”，不判断细节对不对。</AccordionContent>
          </AccordionItem>
          <AccordionItem value="caveat">
            <AccordionTrigger>哪些地方不能直接比</AccordionTrigger>
            <AccordionContent>同一个种子在两个工作流上不会出同一个画面。S05、S51、S56、S80 构图很接近，可以直接比；S41 和 S68 的调度不同（S41 的 U24 版拍出了箱子里发红光的点火核心，INT8 版没有），这两条的数字里混有内容差异。</AccordionContent>
          </AccordionItem>
          <AccordionItem value="sample">
            <AccordionTrigger>样本有多大</AccordionTrigger>
            <AccordionContent>每个镜头只有一条，共 6 对。这是抽样，不是统计结论。U24 生成更慢：6 条里 3 条耗时与 INT8 持平，另外 3 条更慢，最慢的一条 530 秒对 306 秒。</AccordionContent>
          </AccordionItem>
        </Accordion>
      </section>
    </div>
  )
}
