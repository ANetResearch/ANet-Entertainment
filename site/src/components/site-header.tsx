import { useState } from "react"
import { Icon } from "@/components/icon"
import { useTheme } from "@/components/theme"
import { LinkButton } from "@/components/link-button"
import { Button } from "@/components/ui/button"
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from "@/components/ui/sheet"
import { Tooltip, TooltipContent, TooltipTrigger } from "@/components/ui/tooltip"
import { REPO } from "@/data/catalog"
import { asset } from "@/lib/format"
import { Link, useLink, useRoute } from "@/lib/router"
import { cn } from "@/lib/utils"

const nav = [
  { to: "/", label: "片库", match: (p: string) => p === "/" || p.startsWith("/watch") },
  { to: "/script/xinghuo", label: "剧本", match: (p: string) => p.startsWith("/script") && p !== "/script/we3" },
  { to: "/script/we3", label: "流浪地球3 台本", match: (p: string) => p === "/script/we3" },
  { to: "/lab/zm-u24", label: "实验室", match: (p: string) => p.startsWith("/lab") },
]

export function Brand({ className }: { className?: string }) {
  return (
    <Link to="/" className={cn("flex items-center gap-2.5 rounded-md outline-none focus-visible:ring-2 focus-visible:ring-ring", className)} aria-label="ANET Entertainment 首页">
      <img src={asset("brand/anet-smiley.png")} alt="" width={28} height={28} className="size-7 rounded-[7px]" />
      <span className="text-[15px] font-bold tracking-[-0.02em]">
        ANET <span className="font-medium text-muted-foreground">Entertainment</span>
      </span>
    </Link>
  )
}

function NavLink({ to, label, active, onNavigate }: { to: string; label: string; active: boolean; onNavigate?: () => void }) {
  const l = useLink(to)
  return (
    <a {...l} onClick={(e) => { l.onClick(e); onNavigate?.() }} aria-current={active ? "page" : undefined}
      className={cn("rounded-full px-3 py-1.5 text-sm font-medium text-muted-foreground transition-colors duration-(--duration-quick) hover:text-foreground focus-visible:ring-2 focus-visible:ring-ring focus-visible:outline-none", active && "text-foreground")}>
      {label}
    </a>
  )
}

export function SiteHeader() {
  const { path } = useRoute()
  const { theme, toggle } = useTheme()
  const [open, setOpen] = useState(false)
  const base = import.meta.env.BASE_URL
  return (
    <header className="sticky top-0 z-40 border-b border-border/70 bg-background/85 backdrop-blur-md">
      <div className="mx-auto flex h-14 max-w-[1240px] items-center gap-2 px-4 sm:px-6">
        <Brand />
        <nav className="ml-4 hidden items-center md:flex" aria-label="主导航">
          {nav.map((n) => <NavLink key={n.to} {...n} active={n.match(path)} />)}
          <a href={`${base}kllm/`} className="rounded-full px-3 py-1.5 text-sm font-medium text-muted-foreground transition-colors duration-(--duration-quick) hover:text-foreground focus-visible:ring-2 focus-visible:ring-ring focus-visible:outline-none">kLLM 样例</a>
        </nav>
        <div className="ml-auto flex items-center gap-1">
          <Tooltip>
            <TooltipTrigger render={<Button variant="ghost" size="icon" aria-label={theme === "dark" ? "切换到浅色" : "切换到深色"} onClick={toggle} />}>
              <Icon name={theme === "dark" ? "sun" : "moon"} size={17} />
            </TooltipTrigger>
            <TooltipContent>{theme === "dark" ? "浅色" : "深色"}</TooltipContent>
          </Tooltip>
          <Tooltip>
            <TooltipTrigger render={<LinkButton variant="ghost" size="icon" aria-label="GitHub 仓库" href={REPO} target="_blank" rel="noreferrer" />}>
              <Icon name="github" size={17} />
            </TooltipTrigger>
            <TooltipContent>GitHub</TooltipContent>
          </Tooltip>
          <Sheet open={open} onOpenChange={setOpen}>
            <SheetTrigger render={<Button variant="ghost" size="icon" className="md:hidden" aria-label="菜单" />}>
              <Icon name={open ? "x" : "menu"} size={18} />
            </SheetTrigger>
            <SheetContent side="top" className="pb-6">
              <SheetHeader><SheetTitle>ANET Entertainment</SheetTitle></SheetHeader>
              <nav className="flex flex-col gap-1 px-2" aria-label="主导航">
                {nav.map((n) => <NavLink key={n.to} {...n} active={n.match(path)} onNavigate={() => setOpen(false)} />)}
                <a href={`${base}kllm/`} className="rounded-full px-3 py-1.5 text-sm font-medium text-muted-foreground">kLLM 样例</a>
              </nav>
            </SheetContent>
          </Sheet>
        </div>
      </div>
    </header>
  )
}
