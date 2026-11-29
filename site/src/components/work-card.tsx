import { Icon } from "@/components/icon"
import { Tilt } from "@/components/motion/tilt"
import { Badge } from "@/components/ui/badge"
import { kindLabel, type Work } from "@/data/catalog"
import { asset, clock } from "@/lib/format"
import { useLink } from "@/lib/router"

export function WorkCard({ w }: { w: Work }) {
  const link = useLink(`/watch/${w.id}`)
  return (
    <Tilt>
      <a {...link} className="group block h-full rounded-[24px] bg-card outline-none focus-visible:ring-2 focus-visible:ring-ring">
        <div className="relative aspect-video overflow-hidden rounded-t-[24px] bg-black">
          <img src={asset(w.poster)} alt="" loading="lazy" className="media-zoom size-full object-cover" />
          <Badge className="absolute top-3 left-3 bg-[#141412]/75 text-[#F0EFEB] backdrop-blur-sm">{kindLabel[w.kind]}</Badge>
          <span className="tnum absolute right-3 bottom-3 rounded-full bg-[#141412]/75 px-2 py-0.5 text-xs font-medium text-[#F0EFEB] backdrop-blur-sm">
            {w.episodes ? `${w.episodes.length} 集 · ${Math.round(w.seconds / 60)} 分钟` : clock(w.seconds)}
          </span>
        </div>
        <div className="px-6 pt-5 pb-6">
          <div className="flex items-baseline justify-between gap-3">
            <h3 className="text-xl font-bold tracking-[-0.02em]">{w.title}</h3>
            <span className="kicker shrink-0">{w.en}</span>
          </div>
          <p className="mt-2 line-clamp-2 text-sm leading-relaxed text-muted-foreground">{w.tagline}</p>
          <span className="mt-4 inline-flex items-center gap-1 text-sm font-semibold">
            观看
            <span className="transition-transform duration-(--learn-in) ease-(--learn-ease) group-hover:translate-x-(--learn-shift)"><Icon name="arrow-right" size={15} /></span>
          </span>
        </div>
      </a>
    </Tilt>
  )
}
