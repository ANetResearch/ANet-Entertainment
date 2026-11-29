// A link that looks like a shadcn Button. Navigation stays a real <a> (role link), so it is not rendered through Button.
import type { VariantProps } from "class-variance-authority"
import type { AnchorHTMLAttributes } from "react"
import { buttonVariants } from "@/components/ui/button"
import { cn } from "@/lib/utils"

export function LinkButton({ className, variant, size, ...props }: AnchorHTMLAttributes<HTMLAnchorElement> & VariantProps<typeof buttonVariants>) {
  return <a className={cn(buttonVariants({ variant, size }), className)} {...props} />
}
