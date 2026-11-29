#!/usr/bin/env python3
"""Rebuild src/styles/transitions.css from a checkout of https://github.com/Jakubantalik/transitions.dev.
The recipes are pasted verbatim (the skill forbids rewriting them); only the list of recipes is ours.
usage: python site/scripts/sync_transitions.py /path/to/transitions.dev"""
import os, re, sys
src = os.path.join(sys.argv[1], "skills", "transitions-dev")
use = ["04-text-states-swap", "05-menu-dropdown", "06-modal", "07-panel-reveal", "08-page-side-by-side", "14-skeleton-reveal", "16-tabs-sliding",
       "17-tooltip", "18-texts-reveal", "19-card-tilt", "21-accordion", "24-learn-more-hover", "36-number-subtle-change"]
out = ["/* transitions.dev recipes, pasted verbatim from skills/transitions-dev (https://github.com/Jakubantalik/transitions.dev).\n"
       "   Do not edit by hand: regenerate with site/scripts/sync_transitions.py. See THIRD_PARTY_NOTICES.md. */\n", open(os.path.join(src, "_root.css")).read()]
for u in use:
    md = open(os.path.join(src, u + ".md")).read()
    out.append(f"\n/* ── {u} ── */\n" + re.search(r"```css\n(.*?)```", md.split("## CSS", 1)[1], re.S).group(1))
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "styles", "transitions.css")
open(dst, "w").write("\n".join(out)); print("wrote", os.path.normpath(dst))
