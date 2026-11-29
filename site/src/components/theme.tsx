import { createContext, useContext, useEffect, useState, type ReactNode } from "react"

type Theme = "light" | "dark"
const Ctx = createContext<{ theme: Theme; toggle: () => void }>({ theme: "dark", toggle: () => {} })
const read = (): Theme => {
  try {
    const s = localStorage.getItem("theme")
    if (s === "light" || s === "dark") return s
  } catch {}
  return matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark"
}
export function ThemeProvider({ children }: { children: ReactNode }) {
  const [theme, setTheme] = useState<Theme>(read)
  useEffect(() => {
    document.documentElement.classList.toggle("dark", theme === "dark")
    document.documentElement.dataset.theme = theme
  }, [theme])
  const toggle = () =>
    setTheme((t) => {
      const n = t === "dark" ? "light" : "dark"
      try {
        localStorage.setItem("theme", n)
      } catch {}
      return n
    })
  return <Ctx.Provider value={{ theme, toggle }}>{children}</Ctx.Provider>
}
export const useTheme = () => useContext(Ctx)
