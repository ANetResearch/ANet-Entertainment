// Every icon on the site goes through morphicons: icon data (Lucide nodes or a path string) in, a morphing SVG out.
// Swapping the `name` prop morphs one icon into the other.
import { MorphIcon } from "morphicons/react"
import type { IconInput } from "morphicons/react"
import {
  ArrowRight, ArrowUpRight, Captions, CaptionsOff, Check, ChevronDown, ChevronLeft, ChevronRight, ChevronUp, Clapperboard, Columns2,
  Download, Ellipsis, Film, FlaskConical, Info, Lock, Maximize, Menu, Minimize, Moon, Pause, Play, Repeat, RotateCcw, ScanSearch,
  SplitSquareHorizontal, StepBack, StepForward, Sun, Tv, Volume2, VolumeX, X, ZoomIn,
} from "lucide"

// GitHub mark in Lucide's stroke style (brand icons are not in Lucide 1.x).
const Github: IconInput = [
  ["path", { d: "M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4" }],
  ["path", { d: "M9 18c-4.51 2-5-2-7-2" }],
]

const icons = {
  "arrow-right": ArrowRight, "arrow-up-right": ArrowUpRight, captions: Captions, "captions-off": CaptionsOff, check: Check,
  "chevron-down": ChevronDown, "chevron-left": ChevronLeft, "chevron-right": ChevronRight, "chevron-up": ChevronUp,
  clapperboard: Clapperboard, columns: Columns2, download: Download, ellipsis: Ellipsis, film: Film, flask: FlaskConical, github: Github,
  info: Info, lock: Lock, maximize: Maximize, menu: Menu, minimize: Minimize, moon: Moon, pause: Pause, play: Play, repeat: Repeat,
  restart: RotateCcw, loupe: ScanSearch, wipe: SplitSquareHorizontal, "step-back": StepBack, "step-forward": StepForward, sun: Sun, tv: Tv,
  volume: Volume2, "volume-off": VolumeX, x: X, "zoom-in": ZoomIn,
} satisfies Record<string, IconInput>

export type IconName = keyof typeof icons

export function Icon({ name, size = 16, label, className, strokeWidth = 1.75 }: { name: IconName; size?: number; label?: string; className?: string; strokeWidth?: number }) {
  return <MorphIcon icon={icons[name]} size={size} label={label} className={className} strokeWidth={strokeWidth} reducedMotion="user" spring="snappy" />
}
