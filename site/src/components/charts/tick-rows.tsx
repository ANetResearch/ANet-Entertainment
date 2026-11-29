// Lieflat Charts F5 "Tick Rows" (templates/basics-gallery.html, block "C1 · tick rows").
// One row per category, one tick per unit, a dot under every fifth tick, the total at the row end.
import { el, FAINT, GRID, INK, LABEL, RUNG, rnd, tip, txt } from "@/lib/lieflat"
import { ChartCard, LfSvg } from "./chart-card"

export type TickRow = { name: string; value: number; note?: string }

export function TickRows({ rows, per, format, title, sub, source, legend }: { rows: TickRow[]; per: number; format: (v: number) => string; title: string; sub: string; source: string; legend: string }) {
  const draw = (s: SVGSVGElement) => {
    const most = Math.max(...rows.map((r) => Math.round(r.value / per)))
    const y0 = (i: number) => 44 + i * Math.min(44, 250 / rows.length), X0 = 104, PX = Math.min(6.9, 236 / most)
    rows.forEach(({ name, value, note }, i) => {
      const y = y0(i), v = Math.round(value / per)
      txt(s, { x: 94, y: y + 3, "font-size": 8, "font-weight": 700, fill: LABEL, "text-anchor": "end", "letter-spacing": ".08em", class: "fade", style: `animation-delay:${i * 0.08}s` }, name)
      el(s, "line", { x1: X0, y1: y + 9, x2: X0 + most * PX, y2: y + 9, stroke: GRID, "stroke-width": 0.6, class: "fade", style: `animation-delay:${i * 0.08}s` })
      for (let k = 0; k < v; k++) {
        const x = X0 + k * PX + PX / 2, h = 9 + rnd(k + 1, i + 2) * 6
        el(s, "line", { x1: x, y1: y + 9, x2: x, y2: y + 9 - h, stroke: INK, "stroke-width": 0.9, opacity: 0.55 + rnd(k + 3, i + 5) * 0.45, class: "fade", style: `animation-delay:${i * 0.08 + k * 0.012}s` })
        if (k % 5 === 4) el(s, "circle", { cx: x, cy: y + 13, r: 0.8, fill: FAINT, class: "fade", style: `animation-delay:${i * 0.08 + k * 0.012}s` })
      }
      const lab = txt(s, { x: X0 + v * PX + 8, y: y + 4, "font-size": 10.5, "font-weight": 800, fill: INK, class: "fade", style: `animation-delay:${0.4 + i * 0.08}s` }, format(value))
      tip(lab, `${name}: ${format(value)}${note ? " · " + note : ""}`)
    })
    txt(s, { x: 200, y: 308, "font-size": 7, "font-weight": 600, fill: RUNG, "text-anchor": "middle", "letter-spacing": ".12em", class: "fade", style: "animation-delay:.9s" }, legend)
  }
  return (
    <ChartCard title={title} sub={sub} source={source}>
      <LfSvg draw={draw} deps={[rows]} label={`${title}。${rows.map((r) => `${r.name} ${format(r.value)}`).join("；")}`} />
    </ChartCard>
  )
}
