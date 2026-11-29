// Lieflat Charts F6 "Paired Rungs" (templates/basics-gallery.html, block "C2 · paired rungs").
// Two ladders per category: faint = before, ink = after; every rung is one countable unit.
import { el, GRID, INK, MUTED, RUNG, rnd, tip, txt } from "@/lib/lieflat"
import { ChartCard, LfSvg } from "./chart-card"

export type RungRow = { name: string; was: number; now: number }

export function PairedRungs({ rows, rung, unit, title, sub, source, legend }: { rows: RungRow[]; rung: number; unit: string; title: string; sub: string; source: string; legend: string }) {
  const draw = (s: SVGSVGElement) => {
    const gap = 340 / rows.length
    const x0 = (i: number) => 30 + gap / 2 + i * gap, base = 258
    const top = Math.max(...rows.flatMap((r) => [r.was, r.now])) / rung
    const step = Math.min(5.4, 215 / top), HW = Math.min(10, gap / 5.2)
    rows.forEach(({ name, was, now }, i) => {
      const xa = x0(i) - HW - 3, xb = x0(i) + HW + 3
      const nw = Math.round(was / rung), nn = Math.round(now / rung)
      for (let k = 0; k < nw; k++) {
        const y = base - k * step, w = HW - 1.2 + rnd(k + 1, i + 2) * 2.4
        el(s, "line", { x1: xa - w, y1: y, x2: xa + w, y2: y, stroke: RUNG, "stroke-width": 1, opacity: 0.5 + rnd(k + 2, i + 3) * 0.4, class: "fade", style: `animation-delay:${i * 0.08 + k * 0.01}s` })
      }
      for (let k = 0; k < nn; k++) {
        const y = base - k * step, w = HW - 1.2 + rnd(k + 1, i + 7) * 2.4
        el(s, "line", { x1: xb - w, y1: y, x2: xb + w, y2: y, stroke: INK, "stroke-width": 1, opacity: 0.6 + rnd(k + 2, i + 8) * 0.4, class: "fade", style: `animation-delay:${0.15 + i * 0.08 + k * 0.01}s` })
      }
      const num = txt(s, { x: x0(i) + 1.5, y: base - (nn - 1) * step - 9, "font-size": 9, "font-weight": 800, fill: INK, "text-anchor": "start", class: "fade", style: `animation-delay:${0.5 + i * 0.08}s` }, now.toLocaleString("en-US"))
      tip(num, `${name}: ${was.toLocaleString("en-US")} → ${now.toLocaleString("en-US")} ${unit}`)
      txt(s, { x: x0(i) - 1.5, y: base - (nw - 1) * step - 9, "font-size": 7.5, "font-weight": 700, fill: RUNG, "text-anchor": "end", class: "fade", style: `animation-delay:${0.5 + i * 0.08}s` }, was.toLocaleString("en-US"))
      txt(s, { x: x0(i), y: base + 18, "font-size": 7.5, "font-weight": 700, fill: MUTED, "text-anchor": "middle", "letter-spacing": ".08em", class: "fade", style: `animation-delay:${i * 0.08}s` }, name)
    })
    el(s, "line", { x1: 30, y1: base + 4, x2: 370, y2: base + 4, stroke: GRID, "stroke-width": 0.8, class: "fade" })
    txt(s, { x: 200, y: 306, "font-size": 7, "font-weight": 600, fill: RUNG, "text-anchor": "middle", "letter-spacing": ".12em", class: "fade", style: "animation-delay:1s" }, legend)
  }
  return (
    <ChartCard title={title} sub={sub} source={source}>
      <LfSvg draw={draw} deps={[rows]} label={`${title}。${rows.map((r) => `${r.name} ${r.was} 到 ${r.now} ${unit}`).join("；")}`} />
    </ChartCard>
  )
}
