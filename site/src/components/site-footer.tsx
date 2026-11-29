import { Separator } from "@/components/ui/separator"
import { REPO } from "@/data/catalog"
import { asset } from "@/lib/format"
import { Brand } from "./site-header"

const credits = [
  ["图表与表格", "Lieflat Charts", "https://github.com/larashero3-dotcom/lieflat-charts"],
  ["动效", "transitions.dev", "https://github.com/Jakubantalik/transitions.dev"],
  ["图标", "morphicons", "https://github.com/guillermolg00/morphicons"],
  ["组件", "shadcn/ui", "https://ui.shadcn.com"],
]

export function SiteFooter() {
  return (
    <footer className="mt-24 border-t border-border">
      <div className="mx-auto grid max-w-[1240px] gap-10 px-4 py-12 sm:px-6 md:grid-cols-[1.4fr_1fr_1fr]">
        <div>
          <Brand />
          <p className="mt-4 max-w-sm text-sm leading-relaxed text-muted-foreground">
            围绕 Agent Network 的科幻科普影像。同人性质的番外创作，人物与情节均为原创，不代表《流浪地球》官方。
          </p>
          <a href="https://agentnetwork.org.cn/" target="_blank" rel="noreferrer" className="mt-5 inline-block rounded-md focus-visible:ring-2 focus-visible:ring-ring focus-visible:outline-none" aria-label="Agent Network 官网">
            <img src={asset("brand/agent-network-logo.svg")} alt="Agent Network" className="h-7 w-auto" />
          </a>
        </div>
        <div>
          <div className="kicker">仓库</div>
          <ul className="mt-3 space-y-2 text-sm">
            <li><a className="hover:underline" href={REPO} target="_blank" rel="noreferrer">GitHub 仓库</a></li>
            <li><a className="hover:underline" href={`${REPO}/releases`} target="_blank" rel="noreferrer">成片发布</a></li>
            <li><a className="hover:underline" href={`${REPO}/blob/main/docs/pipeline.md`} target="_blank" rel="noreferrer">制作流程</a></li>
            <li><a className="hover:underline" href={`${REPO}/blob/main/THIRD_PARTY_NOTICES.md`} target="_blank" rel="noreferrer">第三方声明</a></li>
          </ul>
        </div>
        <div>
          <div className="kicker">本站使用</div>
          <ul className="mt-3 space-y-2 text-sm">
            {credits.map(([what, name, url]) => (
              <li key={name} className="flex gap-2">
                <span className="w-20 shrink-0 text-muted-foreground">{what}</span>
                <a className="hover:underline" href={url} target="_blank" rel="noreferrer">{name}</a>
              </li>
            ))}
          </ul>
        </div>
      </div>
      <Separator />
      <div className="mx-auto max-w-[1240px] px-4 py-5 text-xs text-muted-foreground sm:px-6">视频由 AutoDL 上的 MiniMax H3 生成，分镜图由 gpt-image 生成。</div>
    </footer>
  )
}
