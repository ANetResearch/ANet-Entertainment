// transitions.dev #19 "Card hover tilt": pointer tracked on the flat outer wrapper, the inner card tilts.
import { useRef, type ReactNode } from "react"
import { cn } from "@/lib/utils"

export function Tilt({ children, className, max = 5 }: { children: ReactNode; className?: string; max?: number }) {
  const ref = useRef<HTMLDivElement>(null)
  const card = useRef<HTMLDivElement>(null)
  const fine = () => matchMedia("(hover: hover) and (pointer: fine)").matches && !matchMedia("(prefers-reduced-motion: reduce)").matches
  return (
    <div ref={ref} className={cn("t-tilt", className)}
      onPointerMove={(e) => {
        const el = ref.current
        if (!el || !fine()) return
        const r = el.getBoundingClientRect()
        const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height
        el.style.setProperty("--tilt-rx", `${(0.5 - y) * max * 2}deg`)
        el.style.setProperty("--tilt-ry", `${(x - 0.5) * max * 2}deg`)
        el.style.setProperty("--tilt-gx", `${x * 100}%`)
        el.style.setProperty("--tilt-gy", `${y * 100}%`)
        el.classList.add("is-hover")
        card.current?.classList.add("is-tilting")
      }}
      onPointerLeave={() => {
        const el = ref.current
        if (!el) return
        el.classList.remove("is-hover")
        card.current?.classList.remove("is-tilting")
        el.style.setProperty("--tilt-rx", "0deg")
        el.style.setProperty("--tilt-ry", "0deg")
      }}>
      <div ref={card} className="t-tilt-card h-full">
        {children}
        <div className="t-tilt-glare" />
      </div>
    </div>
  )
}
