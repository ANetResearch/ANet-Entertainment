import { createContext, useCallback, useContext, useEffect, useMemo, useState, type MouseEvent, type ReactNode } from "react"

const BASE = import.meta.env.BASE_URL.replace(/\/$/, "")
const strip = (p: string) => (p.startsWith(BASE) ? p.slice(BASE.length) : p).replace(/\/+$/, "") || "/"
const Ctx = createContext<{ path: string; go: (to: string) => void }>({ path: "/", go: () => {} })

export function Router({ children }: { children: ReactNode }) {
  const [path, setPath] = useState(() => strip(location.pathname))
  useEffect(() => {
    const on = () => setPath(strip(location.pathname))
    addEventListener("popstate", on)
    return () => removeEventListener("popstate", on)
  }, [])
  const go = useCallback((to: string) => {
    const [p, hash] = to.split("#")
    if (strip(location.pathname) !== p) {
      history.pushState(null, "", BASE + (p === "/" ? "/" : p + "/") + (hash ? "#" + hash : ""))
      setPath(p)
      if (!hash) scrollTo({ top: 0, behavior: "instant" as ScrollBehavior })
    }
    if (hash) requestAnimationFrame(() => document.getElementById(hash)?.scrollIntoView({ behavior: "smooth" }))
  }, [])
  const v = useMemo(() => ({ path, go }), [path, go])
  return <Ctx.Provider value={v}>{children}</Ctx.Provider>
}
export const useRoute = () => useContext(Ctx)
export const href = (to: string) => {
  const [p, hash] = to.split("#")
  return BASE + (p === "/" ? "/" : p + "/") + (hash ? "#" + hash : "")
}
/** Props for an in-site link: spread onto an <a> or a Button rendered as <a>. */
export function useLink(to: string) {
  const { go } = useRoute()
  return {
    href: href(to),
    onClick: (e: MouseEvent) => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return
      e.preventDefault()
      go(to)
    },
  }
}
export function Link({ to, children, className, ...rest }: { to: string; children: ReactNode; className?: string; "aria-label"?: string }) {
  const p = useLink(to)
  return (
    <a {...p} className={className} {...rest}>
      {children}
    </a>
  )
}
