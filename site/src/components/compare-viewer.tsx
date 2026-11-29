import { useCallback, useEffect, useRef, useState, type PointerEvent as RPointerEvent } from "react"
import { Icon } from "@/components/icon"
import { SlidingTabs } from "@/components/motion/sliding-tabs"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { Slider } from "@/components/ui/slider"
import { Tooltip, TooltipContent, TooltipTrigger } from "@/components/ui/tooltip"
import { asset } from "@/lib/format"
import { cn } from "@/lib/utils"

type Mode = "side" | "wipe"
const W = 1344, H = 768, FPS = 24, CW = 560, CH = 320
const rates = ["0.25", "0.5", "1"].map((v) => ({ value: v, label: `${v}× 速` }))
const zooms = ["1", "2", "3", "4"].map((v) => ({ value: v, label: `放大 ${v}×` }))

/** Two takes of the same shot, locked to one clock. Side by side with a pixel loupe, or a draggable wipe. */
export function CompareViewer({ a, b, labelA, labelB, focus }: { a: { src: string; poster: string }; b: { src: string; poster: string }; labelA: string; labelB: string; focus?: [number, number] }) {
  const va = useRef<HTMLVideoElement>(null), vb = useRef<HTMLVideoElement>(null)
  const ca = useRef<HTMLCanvasElement>(null), cb = useRef<HTMLCanvasElement>(null)
  const stage = useRef<HTMLDivElement>(null)
  const [mode, setMode] = useState<Mode>("side")
  const [playing, setPlaying] = useState(false)
  const [t, setT] = useState(0)
  const [dur, setDur] = useState(0)
  const [rate, setRate] = useState("1")
  const [zoom, setZoom] = useState("2")
  const [sound, setSound] = useState<"off" | "a" | "b">("off")
  const [pt, setPt] = useState<[number, number]>(focus ?? [0.5, 0.4])
  const [split, setSplit] = useState(50)
  const ptRef = useRef(pt), zoomRef = useRef(2)
  ptRef.current = pt
  zoomRef.current = Number(zoom)

  const paint = useCallback(() => {
    const z = zoomRef.current, [fx, fy] = ptRef.current
    for (const [v, c] of [[va.current, ca.current], [vb.current, cb.current]] as const) {
      if (!v || !c || v.readyState < 2) continue
      const cw = c.width, ch = c.height, sw = Math.min(W, cw / z), sh = Math.min(H, ch / z)
      const sx = Math.max(0, Math.min(W - sw, fx * W - sw / 2)), sy = Math.max(0, Math.min(H - sh, fy * H - sh / 2))
      const g = c.getContext("2d")
      if (!g) continue
      g.imageSmoothingEnabled = false
      g.drawImage(v, sx, sy, sw, sh, 0, 0, cw, ch)
    }
  }, [])

  // one clock: A leads, B is pulled back whenever it drifts more than a frame and a half
  useEffect(() => {
    let raf = 0
    const tick = () => {
      const A = va.current, B = vb.current
      if (A && B) {
        if (Math.abs(B.currentTime - A.currentTime) > 1.5 / FPS) B.currentTime = A.currentTime
        setT(A.currentTime)
        paint()
      }
      raf = requestAnimationFrame(tick)
    }
    if (playing) raf = requestAnimationFrame(tick)
    return () => cancelAnimationFrame(raf)
  }, [playing, paint])

  useEffect(() => {
    paint()
  }, [pt, zoom, mode, paint])

  // new shot: reload both, keep playing if we were
  useEffect(() => {
    const A = va.current, B = vb.current
    if (!A || !B) return
    A.load(); B.load()
    setT(0)
    if (playing) Promise.all([A.play(), B.play()]).catch(() => setPlaying(false))
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [a.src, b.src])
  useEffect(() => {
    if (focus) setPt(focus)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [a.src])

  useEffect(() => {
    for (const v of [va.current, vb.current]) if (v) v.playbackRate = Number(rate)
  }, [rate, a.src])
  useEffect(() => {
    if (va.current) va.current.muted = sound !== "a"
    if (vb.current) vb.current.muted = sound !== "b"
  }, [sound, a.src])

  const toggle = () => {
    const A = va.current, B = vb.current
    if (!A || !B) return
    if (playing) {
      A.pause(); B.pause(); setPlaying(false)
    } else {
      B.currentTime = A.currentTime
      Promise.all([A.play(), B.play()]).then(() => setPlaying(true)).catch(() => setPlaying(false))
    }
  }
  const seek = (x: number) => {
    const A = va.current, B = vb.current
    if (!A || !B) return
    const n = Math.max(0, Math.min((dur || A.duration || 0) - 0.01, x))
    A.currentTime = n; B.currentTime = n; setT(n)
  }
  const stepBy = (frames: number) => {
    if (playing) toggle()
    seek((va.current?.currentTime ?? 0) + frames / FPS)
  }
  const onMove = (e: RPointerEvent<HTMLDivElement>) => {
    const r = e.currentTarget.getBoundingClientRect()
    setPt([Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)), Math.max(0, Math.min(1, (e.clientY - r.top) / r.height))])
  }
  const drag = (e: RPointerEvent<HTMLDivElement>) => {
    const r = stage.current?.getBoundingClientRect()
    if (r) setSplit(Math.max(0, Math.min(100, ((e.clientX - r.left) / r.width) * 100)))
  }
  const z = Number(zoom)
  const bw = Math.min(1, CW / z / W), bh = Math.min(1, CH / z / H)
  const box = { left: `${Math.max(0, Math.min(1 - bw, pt[0] - bw / 2)) * 100}%`, top: `${Math.max(0, Math.min(1 - bh, pt[1] - bh / 2)) * 100}%`, width: `${bw * 100}%`, height: `${bh * 100}%` }

  const video = (which: "a" | "b") => {
    const s = which === "a" ? a : b, ref = which === "a" ? va : vb
    return (
      <video ref={ref} className="block size-full object-contain" poster={asset(s.poster)} playsInline loop muted preload="auto" crossOrigin="anonymous"
        onLoadedMetadata={(e) => which === "a" && setDur(e.currentTarget.duration)} onLoadedData={paint} onSeeked={paint}>
        <source src={asset(s.src)} type="video/mp4" />
      </video>
    )
  }
  const tag = (which: "a" | "b") => (
    <Badge variant={which === "b" ? "default" : "secondary"} className={cn("pointer-events-none absolute top-3 z-10 font-bold tracking-wide", which === "a" ? "left-3" : mode === "wipe" ? "right-3" : "left-3")}>
      {which === "a" ? labelA : labelB}
    </Badge>
  )

  return (
    <div>
      <div className="mb-3 flex flex-wrap items-center justify-between gap-3">
        <SlidingTabs label="对比方式" value={mode} onChange={setMode} items={[
          { value: "side", label: <><Icon name="columns" size={15} />并排 + 放大镜</> },
          { value: "wipe", label: <><Icon name="wipe" size={15} />滑动对比</> },
        ]} />
        <p className="text-xs text-muted-foreground">{mode === "side" ? "在画面上移动指针（或手指）选择要放大的位置" : "拖动分割线；左侧 INT8，右侧 U24"}</p>
      </div>

      <div ref={stage} className={cn("relative overflow-hidden rounded-[24px] bg-black", mode === "side" ? "grid grid-cols-1 gap-px sm:grid-cols-2" : "aspect-[1344/768]")}
        onPointerMove={mode === "wipe" ? (e) => e.buttons === 1 && drag(e) : undefined} onPointerDown={mode === "wipe" ? drag : undefined}>
        <div className={cn("relative", mode === "side" ? "aspect-[1344/768] cursor-crosshair touch-none" : "absolute inset-0")} onPointerMove={mode === "side" ? onMove : undefined} onPointerDown={mode === "side" ? onMove : undefined}>
          {video("b")}
          {tag("b")}
          {mode === "side" ? <div className="pointer-events-none absolute border border-white/90 mix-blend-difference" style={box} /> : null}
        </div>
        <div className={cn("relative", mode === "side" ? "order-first aspect-[1344/768] cursor-crosshair touch-none" : "absolute inset-0")} style={mode === "wipe" ? { clipPath: `inset(0 ${100 - split}% 0 0)` } : undefined}
          onPointerMove={mode === "side" ? onMove : undefined} onPointerDown={mode === "side" ? onMove : undefined}>
          {video("a")}
          {tag("a")}
          {mode === "side" ? <div className="pointer-events-none absolute border border-white/90 mix-blend-difference" style={box} /> : null}
        </div>
        {mode === "wipe" ? (
          <div role="slider" tabIndex={0} aria-label="分割线位置" aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(split)} className="absolute inset-y-0 z-20 w-11 -translate-x-1/2 cursor-ew-resize touch-none outline-none" style={{ left: `${split}%` }}
            onKeyDown={(e) => { if (e.key === "ArrowLeft") setSplit((s) => Math.max(0, s - 2)); if (e.key === "ArrowRight") setSplit((s) => Math.min(100, s + 2)) }}>
            <div className="absolute inset-y-0 left-1/2 w-px -translate-x-1/2 bg-white/90" />
            <div className="absolute top-1/2 left-1/2 grid size-9 -translate-1/2 place-items-center rounded-full bg-[#F0EFEB] text-[#1C1C1A] shadow-md"><Icon name="wipe" size={16} /></div>
          </div>
        ) : null}
      </div>

      {mode === "side" ? (
        <div className="mt-px grid grid-cols-2 gap-px overflow-hidden rounded-[24px] bg-black">
          {(["a", "b"] as const).map((k) => (
            <div key={k} className="relative">
              <canvas ref={k === "a" ? ca : cb} width={CW} height={CH} className="block aspect-[7/4] w-full" style={{ imageRendering: "pixelated" }} aria-label={`${k === "a" ? labelA : labelB} 放大 ${zoom} 倍`} />
              <Badge variant={k === "b" ? "default" : "secondary"} className="tnum pointer-events-none absolute bottom-3 left-3 font-bold tracking-wide">{k === "a" ? labelA : labelB} · {zoom}×</Badge>
            </div>
          ))}
        </div>
      ) : null}

      <div className="mt-4 flex flex-wrap items-center gap-x-3 gap-y-3">
        <div className="flex items-center gap-1">
          <Tooltip><TooltipTrigger render={<Button variant="ghost" size="icon" aria-label="后退一帧" onClick={() => stepBy(-1)} />}><Icon name="step-back" /></TooltipTrigger><TooltipContent>后退一帧</TooltipContent></Tooltip>
          <Button size="icon-lg" className="rounded-full" aria-label={playing ? "暂停" : "播放"} onClick={toggle}><Icon name={playing ? "pause" : "play"} size={18} /></Button>
          <Tooltip><TooltipTrigger render={<Button variant="ghost" size="icon" aria-label="前进一帧" onClick={() => stepBy(1)} />}><Icon name="step-forward" /></TooltipTrigger><TooltipContent>前进一帧</TooltipContent></Tooltip>
        </div>
        <Slider className="min-w-40 flex-1" aria-label="时间" min={0} max={dur || 1} step={1 / FPS} value={[t]} onValueChange={(v) => seek(Array.isArray(v) ? v[0] : v)} />
        <span className="tnum w-24 text-right text-xs text-muted-foreground">{t.toFixed(2)} / {dur.toFixed(2)} 秒</span>
        <div className="flex items-center gap-2">
          <Select items={rates} value={rate} onValueChange={(v) => setRate(v as string)}>
            <SelectTrigger size="sm" aria-label="播放速度" className="w-[104px]"><SelectValue /></SelectTrigger>
            <SelectContent>{rates.map((r) => <SelectItem key={r.value} value={r.value}>{r.label}</SelectItem>)}</SelectContent>
          </Select>
          {mode === "side" ? (
            <Select items={zooms} value={zoom} onValueChange={(v) => setZoom(v as string)}>
              <SelectTrigger size="sm" aria-label="放大倍数" className="w-[104px]"><SelectValue /></SelectTrigger>
              <SelectContent>{zooms.map((r) => <SelectItem key={r.value} value={r.value}>{r.label}</SelectItem>)}</SelectContent>
            </Select>
          ) : null}
          <Tooltip>
            <TooltipTrigger render={<Button variant="ghost" size="sm" aria-label="声音来源" onClick={() => setSound((s) => (s === "off" ? "a" : s === "a" ? "b" : "off"))} />}>
              <Icon name={sound === "off" ? "volume-off" : "volume"} />{sound === "off" ? "静音" : sound === "a" ? labelA : labelB}
            </TooltipTrigger>
            <TooltipContent>切换声音：静音 / {labelA} / {labelB}</TooltipContent>
          </Tooltip>
        </div>
      </div>
    </div>
  )
}
