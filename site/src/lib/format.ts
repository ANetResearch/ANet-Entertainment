export const clock = (s: number) => {
  const m = Math.floor(s / 60)
  const r = Math.floor(s % 60)
  return `${m}:${String(r).padStart(2, "0")}`
}
export const minutes = (s: number) => `${Math.round(s / 60)} 分钟`
export const asset = (p: string) => (/^https?:/.test(p) ? p : import.meta.env.BASE_URL + p.replace(/^\//, ""))
export const pct = (a: number, b: number) => Math.round((b / a - 1) * 100)
