// Helpers ported from Lieflat Charts `mono-tokens.js` (sections 6, 8, 9): deterministic jitter,
// SVG shortcuts and the scroll-in / click-to-replay reveal. Colours are CSS variables so the
// same chart follows the light and dark palettes.
const NS = "http://www.w3.org/2000/svg"
export const INK = "var(--ink)", PAPER = "var(--paper)", MUTED = "var(--bead)", FAINT = "var(--faint)", GRID = "var(--grid)"
export const RUNG = "var(--rung)", LABEL = "var(--label)"
type Attrs = Record<string, string | number>
export const el = (p: Element, t: string, a: Attrs) => {
  const n = document.createElementNS(NS, t)
  for (const k in a) n.setAttribute(k, String(a[k]))
  p.appendChild(n)
  return n
}
export const txt = (p: Element, a: Attrs, s: string | number) => {
  const n = el(p, "text", a)
  n.textContent = String(s)
  return n
}
export const tip = (n: Element, s: string) => {
  const t = document.createElementNS(NS, "title")
  t.textContent = s
  n.appendChild(t)
}
export const rnd = (i: number, k: number) => Math.abs(((i * 73856093) ^ (k * 19349663)) % 1000) / 1000
/** Plays once when scrolled into view, replays on click. Returns a cleanup. */
export function obsReveal(n: SVGSVGElement, fn: (s: SVGSVGElement) => void) {
  const go = () => {
    n.innerHTML = ""
    fn(n)
  }
  const io = new IntersectionObserver(
    (es) => {
      if (es[0].isIntersecting) {
        go()
        io.disconnect()
      }
    },
    { threshold: 0.3 },
  )
  io.observe(n)
  n.addEventListener("click", go)
  return () => {
    io.disconnect()
    n.removeEventListener("click", go)
  }
}
