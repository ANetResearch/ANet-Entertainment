// Lieflat Charts card skeleton: verdict headline, sub line (legend and scope), the figure, an all-caps source line.
import { useEffect, useRef, type ReactNode } from "react"
import { obsReveal } from "@/lib/lieflat"
import { cn } from "@/lib/utils"

export function ChartCard({ title, sub, source, children, className }: { title: string; sub: string; source: string; children: ReactNode; className?: string }) {
  return (
    <figure className={cn("lf-chart h-fit rounded-[24px] bg-card px-4 pt-6 pb-5 sm:px-7 sm:pt-7", className)}>
      <h3 className="text-[16.5px] leading-snug font-bold tracking-[-0.02em]">{title}</h3>
      <p className="mt-[3px] mb-3.5 text-[11.5px] leading-relaxed text-muted-foreground">{sub}</p>
      {children}
      <figcaption className="src-line mt-2.5">{source}</figcaption>
    </figure>
  )
}

/** An SVG drawn by a Lieflat template renderer; replays on click, redraws when `deps` change. */
export function LfSvg({ draw, deps, label, viewBox = "0 0 400 320" }: { draw: (s: SVGSVGElement) => void; deps: unknown[]; label: string; viewBox?: string }) {
  const ref = useRef<SVGSVGElement>(null)
  useEffect(() => {
    if (!ref.current) return
    return obsReveal(ref.current, draw)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps)
  return <svg ref={ref} viewBox={viewBox} preserveAspectRatio="xMidYMid meet" role="img" aria-label={label} />
}
