// GitHub Pages has no rewrite rules: give every known route its own index.html, and a 404.html for the rest.
import { cpSync, mkdirSync, readFileSync, writeFileSync } from "node:fs"
const dist = new URL("../dist/", import.meta.url).pathname
const routes = ["watch/weixi", "watch/series", "watch/sp01", "lab", "lab/zm-u24", "script", "script/xinghuo", "script/we3", "watch/xinghuo"]
for (const r of routes) {
  mkdirSync(dist + r, { recursive: true })
  cpSync(dist + "index.html", dist + r + "/index.html")
}
cpSync(dist + "index.html", dist + "404.html")
writeFileSync(dist + ".nojekyll", "")
console.log("routes:", routes.length, "index.html bytes:", readFileSync(dist + "index.html").length)
