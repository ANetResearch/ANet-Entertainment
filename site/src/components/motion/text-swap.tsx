// transitions.dev #04 "Text states swap": the three-phase exit / swap / enter sequence.
import { useEffect, useRef, useState } from "react"

export function TextSwap({ text, className }: { text: string; className?: string }) {
  const ref = useRef<HTMLSpanElement>(null)
  const [shown, setShown] = useState(text)
  useEffect(() => {
    const n = ref.current
    if (!n || text === shown) return
    const dur = parseFloat(getComputedStyle(n).getPropertyValue("--text-swap-dur")) || 150
    n.classList.add("is-exit")
    const t = setTimeout(() => {
      setShown(text)
      n.classList.remove("is-exit")
      n.classList.add("is-enter-start")
      void n.offsetWidth
      n.classList.remove("is-enter-start")
    }, dur)
    return () => clearTimeout(t)
  }, [text, shown])
  return (
    <span ref={ref} className={"t-text-swap " + (className ?? "")}>
      {shown}
    </span>
  )
}
