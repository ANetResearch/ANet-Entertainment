import { useEffect, useRef, useState } from "react"
import { Icon } from "@/components/icon"
import { Button } from "@/components/ui/button"
import { Skeleton } from "@/components/ui/skeleton"
import { asset } from "@/lib/format"
import { cn } from "@/lib/utils"

/** Film player: native controls (fullscreen, captions, picture-in-picture) behind a poster with one large play button. */
export function Player({ src, poster, subtitles, title, download, className }: { src: string; poster: string; subtitles?: string | null; title: string; download?: string; className?: string }) {
  const ref = useRef<HTMLVideoElement>(null)
  const [state, setState] = useState<"idle" | "loading" | "playing" | "error">("idle")
  useEffect(() => {
    setState("idle")
    ref.current?.load()
  }, [src])
  const start = () => {
    setState("loading")
    ref.current?.play().catch(() => setState("error"))
  }
  return (
    <div className={cn("relative aspect-video overflow-hidden rounded-[24px] bg-black", className)}>
      <video ref={ref} className="size-full" poster={asset(poster)} preload="none" playsInline controls={state === "playing"} aria-label={title}
        onPlaying={() => setState("playing")} onError={() => setState("error")}>
        <source src={asset(src)} type="video/mp4" />
        {subtitles ? <track kind="subtitles" srcLang="zh" label="中文" src={asset(subtitles)} default /> : null}
      </video>
      {state === "idle" || state === "loading" ? (
        <button type="button" onClick={start} aria-label={`播放《${title}》`} className="group absolute inset-0 grid cursor-pointer place-items-center bg-black/10 outline-none focus-visible:ring-2 focus-visible:ring-white focus-visible:ring-inset">
          <span className="grid size-16 place-items-center rounded-full bg-[#F0EFEB] text-[#1C1C1A] shadow-lg transition-transform duration-(--duration-fast) ease-(--ease-smooth-out) group-hover:scale-105 sm:size-20">
            {state === "loading" ? <Skeleton className="size-6 rounded-full bg-[#1C1C1A]/30" /> : <Icon name="play" size={28} className="translate-x-0.5" />}
          </span>
        </button>
      ) : null}
      {state === "error" ? (
        <div className="absolute inset-0 grid place-items-center bg-black/80 p-6 text-center text-[#F0EFEB]">
          <div>
            <p className="text-sm">这个浏览器无法直接播放该文件。</p>
            {download ? (
              <Button className="mt-4" variant="secondary" nativeButton={false} render={<a href={download} target="_blank" rel="noreferrer" />}>
                <Icon name="download" /> 下载观看
              </Button>
            ) : null}
          </div>
        </div>
      ) : null}
    </div>
  )
}
