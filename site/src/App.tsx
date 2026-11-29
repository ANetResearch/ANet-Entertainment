import { SiteFooter } from "@/components/site-footer"
import { SiteHeader } from "@/components/site-header"
import { ThemeProvider } from "@/components/theme"
import { Button } from "@/components/ui/button"
import { TooltipProvider } from "@/components/ui/tooltip"
import { works } from "@/data/catalog"
import { Router, useLink, useRoute } from "@/lib/router"
import { Home } from "@/pages/home"
import { Lab } from "@/pages/lab"
import { Watch } from "@/pages/watch"

function NotFound() {
  const home = useLink("/")
  return (
    <div className="mx-auto max-w-[1240px] px-4 py-32 text-center sm:px-6">
      <div className="kicker">404</div>
      <h1 className="mt-2 text-4xl font-extrabold tracking-[-0.03em]">这一页不在片库里</h1>
      <Button className="mt-6 rounded-full" nativeButton={false} render={<a {...home} />}>回到首页</Button>
    </div>
  )
}

function Routes() {
  const { path } = useRoute()
  const watch = path.match(/^\/watch\/([\w-]+)$/)
  const page = path === "/" ? <Home /> : watch && works.some((w) => w.id === watch[1]) ? <Watch id={watch[1]} /> : path === "/lab/zm-u24" || path === "/lab" ? <Lab /> : <NotFound />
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
