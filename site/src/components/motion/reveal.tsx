// transitions.dev #18 "Texts reveal": children become staggered lines that rise in when scrolled into view.
import { Children, useEffect, useRef, useState, type ReactNode } from "react"
import { cn } from "@/lib/utils"

export function Reveal({ children, className, as: Tag = "div" }: { children: ReactNode; className?: string; as?: "div" | "section" | "header" }) {
  const ref = useRef<HTMLDivElement>(null)
  const [shown, setShown] = useState(false)
  useEffect(() => {
    const n = ref.current
    if (!n) return
    const io = new IntersectionObserver((es) => {
      if (es[0].isIntersecting) {
        setShown(true)
        io.disconnect()
      }
    }, { threshold: 0.15 })
    io.observe(n)
    return () => io.disconnect()
  }, [])
  return (
    <Tag ref={ref as never} className={cn("t-stagger", shown && "is-shown", className)}>
      {Children.map(children, (c, i) => (
        <div className="t-stagger-line" style={{ transitionDelay: `calc(var(--stagger-stagger) * ${i})` }}>
          {c}
        </div>
      ))}
    </Tag>
  )
}
