// Lieflat Charts F12 "Dumbbell Queue" (templates/basics-gallery.html, block "C8 · dumbbell queue").
// Hollow dot = before, ink dot = after, beads strung between them; one bead is one real unit of the gain.
import { el, FAINT, INK, LABEL, MUTED, PAPER, RUNG, rnd, tip, txt } from "@/lib/lieflat"
import { ChartCard, LfSvg } from "./chart-card"

export type DumbbellRow = { name: string; was: number; now: number }

export function DumbbellQueue({ rows, unit, bead, min, max, title, sub, source, axisLeft, axisRight, legend }: {
  rows: DumbbellRow[]; unit: string; bead: number; min: number; max: number; title: string; sub: string; source: string; axisLeft: string; axisRight: string; legend: string
}) {
  const draw = (s: SVGSVGElement) => {
    const step = Math.min(46, 212 / Math.max(rows.length - 1, 1))
    const y0 = (i: number) => 48 + i * step, X0 = 118, X1 = 364
    const mapX = (v: number) => X0 + ((v - min) / (max - min)) * (X1 - X0)
    rows.forEach(({ name, was, now }, i) => {
      const y = y0(i), xa = mapX(was), xb = mapX(now)
      txt(s, { x: 108, y: y + 3, "font-size": 7.5, "font-weight": 700, fill: LABEL, "text-anchor": "end", "letter-spacing": ".06em", class: "fade", style: `animation-delay:${i * 0.08}s` }, name)
      el(s, "line", { x1: X0 - 6, y1: y, x2: X1 + 6, y2: y, stroke: "var(--grid)", "stroke-width": 0.7, class: "fade", style: `animation-delay:${i * 0.08}s` })
      // beads: one per `bead` units gained, strung between the two dots
      const n = Math.round(Math.abs(now - was) / bead)
      for (let k = 0; k < n; k++) {
        const t = (k + 0.5) / n, x = xb + t * (xa - xb), yy = y + (rnd(k + 1, i + 3) - 0.5) * 2.6
        el(s, "circle", { cx: x, cy: yy, r: 1.5 + rnd(k + 2, i + 4) * 0.9, fill: MUTED, opacity: 0.85, class: "pop", style: `animation-delay:${0.3 + i * 0.08 + k * 0.03}s` })
      }
      el(s, "circle", { cx: xa, cy: y, r: 4.2, fill: PAPER, stroke: INK, "stroke-width": 1.3, class: "pop", style: `animation-delay:${0.2 + i * 0.08}s` })
      const after = el(s, "circle", { cx: xb, cy: y, r: 4.6, fill: INK, class: "pop", style: `animation-delay:${0.6 + i * 0.08}s` })
      tip(after, `${name}: ${was} → ${now} ${unit}`)
      txt(s, { x: xa - 10, y: y - 8, "font-size": 8.5, "font-weight": 700, fill: RUNG, "text-anchor": "end", class: "fade", style: `animation-delay:${0.3 + i * 0.08}s` }, was)
      txt(s, { x: xb + 10, y: y - 8, "font-size": 10, "font-weight": 800, fill: INK, class: "fade", style: `animation-delay:${0.7 + i * 0.08}s` }, now)
    })
    txt(s, { x: X0, y: 292, "font-size": 7, "font-weight": 600, fill: FAINT, class: "fade" }, axisLeft)
    txt(s, { x: X1, y: 292, "font-size": 7, "font-weight": 600, fill: FAINT, "text-anchor": "end", class: "fade" }, axisRight)
    txt(s, { x: 200, y: 310, "font-size": 7, "font-weight": 600, fill: RUNG, "text-anchor": "middle", "letter-spacing": ".12em", class: "fade", style: "animation-delay:1s" }, legend)
  }
  return (
    <ChartCard title={title} sub={sub} source={source}>
      <LfSvg draw={draw} deps={[rows]} label={`${title}。${rows.map((r) => `${r.name} ${r.was} 到 ${r.now}`).join("；")}`} />
    </ChartCard>
  )
}
