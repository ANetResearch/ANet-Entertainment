import { SiteFooter } from "@/components/site-footer"
import { SiteHeader } from "@/components/site-header"
import { ThemeProvider } from "@/components/theme"
import { LinkButton } from "@/components/link-button"
import { TooltipProvider } from "@/components/ui/tooltip"
import { works } from "@/data/catalog"
import { We3 } from "@/pages/we3"
import { Router, useLink, useRoute } from "@/lib/router"
import { Home } from "@/pages/home"
import { Lab } from "@/pages/lab"
import { Script } from "@/pages/script"
import { Watch } from "@/pages/watch"

function NotFound() {
  const home = useLink("/")
  return (
    <div className="mx-auto max-w-[1240px] px-4 py-32 text-center sm:px-6">
      <div className="kicker">404</div>
      <h1 className="mt-2 text-4xl font-extrabold tracking-[-0.03em]">这一页不在片库里</h1>
      <LinkButton className="mt-6 rounded-full" {...home}>回到首页</LinkButton>
    </div>
  )
}

function Routes() {
  const { path } = useRoute()
  const watch = path.match(/^\/watch\/([\w-]+)$/)
  const page = path === "/" ? <Home /> : watch && works.some((w) => w.id === watch[1]) ? <Watch id={watch[1]} /> : path === "/lab/zm-u24" || path === "/lab" ? <Lab /> : path === "/script/we3" ? <We3 /> : path === "/script/xinghuo" || path === "/script" ? <Script /> : <NotFound />
  return <main key={path} className="route-enter">{page}</main>
}

export default function App() {
  return (
    <ThemeProvider>
      <TooltipProvider delay={80}>
        <Router>
          <SiteHeader />
          <Routes />
          <SiteFooter />
        </Router>
      </TooltipProvider>
    </ThemeProvider>
  )
}
