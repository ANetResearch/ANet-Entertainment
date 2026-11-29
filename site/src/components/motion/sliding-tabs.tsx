// transitions.dev #16 "Tabs sliding": the recipe's markup and pill maths, as a React component.
import { useCallback, useEffect, useLayoutEffect, useRef, type ReactNode } from "react"
import { cn } from "@/lib/utils"

export type TabItem<T extends string> = { value: T; label: ReactNode }

export function SlidingTabs<T extends string>({ items, value, onChange, label, className }: { items: TabItem<T>[]; value: T; onChange: (v: T) => void; label: string; className?: string }) {
  const bar = useRef<HTMLDivElement>(null)
  const pill = useRef<HTMLSpanElement>(null)
  const first = useRef(true)
  const move = useCallback((animate: boolean) => {
    const b = bar.current, p = pill.current
    const tab = b?.querySelector<HTMLElement>('[aria-selected="true"]')
    if (!b || !p || !tab) return
    if (!animate) {
      const prev = p.style.transition
      p.style.transition = "none"
      p.style.transform = `translateX(${tab.offsetLeft}px)`
      p.style.width = `${tab.offsetWidth}px`
      void p.offsetWidth
      p.style.transition = prev
    } else {
      p.style.transform = `translateX(${tab.offsetLeft}px)`
      p.style.width = `${tab.offsetWidth}px`
    }
  }, [])
  useLayoutEffect(() => {
    move(!first.current)
    first.current = false
  }, [value, move])
  useEffect(() => {
    const on = () => move(false)
    addEventListener("resize", on)
    document.fonts?.ready.then(on)
    return () => removeEventListener("resize", on)
  }, [move])
  return (
    <div className={cn("overflow-x-auto [scrollbar-width:none]", className)}>
      <div className="t-tabs" role="tablist" aria-label={label} ref={bar}>
        <span className="t-tabs-pill" aria-hidden="true" ref={pill} />
        {items.map((it) => (
          <button key={it.value} type="button" className="t-tab" role="tab" aria-selected={it.value === value} tabIndex={it.value === value ? 0 : -1} onClick={() => onChange(it.value)}
            onKeyDown={(e) => {
              const i = items.findIndex((x) => x.value === value)
              const n = e.key === "ArrowRight" ? i + 1 : e.key === "ArrowLeft" ? i - 1 : -1
              if (n >= 0 && n < items.length) {
                onChange(items[n].value)
                requestAnimationFrame(() => bar.current?.querySelector<HTMLElement>('[aria-selected="true"]')?.focus())
              }
            }}>
            {it.label}
          </button>
        ))}
      </div>
    </div>
  )
}
