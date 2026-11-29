# Third-party notices

The website under `site/` is built with the projects below. Nothing here changes their licences; read each project's own licence file for the terms.

| Project | Used for | Licence | What is in this repository |
|---|---|---|---|
| [Lieflat Charts](https://github.com/larashero3-dotcom/lieflat-charts) by 躺在废墟里 | Every chart, and the palette and card grammar the tables follow | PolyForm Noncommercial 1.0.0 | Three chart renderers adapted from `templates/basics-gallery.html` (F5 Tick Rows, F6 Paired Rungs, F12 Dumbbell Queue) and helpers ported from `mono-tokens.js`, in `site/src/components/charts/` and `site/src/lib/lieflat.ts` |
| [transitions.dev](https://github.com/Jakubantalik/transitions.dev) by Jakub Antalik | Every transition and motion token | Transitions.dev License (free to use and ship; the library itself may not be redistributed as a competing product) | Thirteen recipes and the token block, pasted verbatim into `site/src/styles/transitions.css` by `site/scripts/sync_transitions.py` |
| [morphicons](https://github.com/guillermolg00/morphicons) by Guillermo | Every icon and icon morph | MIT | npm dependency |
| [Lucide](https://lucide.dev) | Icon path data fed to morphicons | ISC | npm dependency |
| [shadcn/ui](https://ui.shadcn.com) | UI components | MIT | Generated components in `site/src/components/ui/` |
| [Base UI](https://base-ui.com) | Component primitives under shadcn/ui | MIT | npm dependency |
| [Inter](https://rsms.me/inter/) | Typeface | SIL Open Font License 1.1 | npm dependency (`@fontsource-variable/inter`) |
| [Tailwind CSS](https://tailwindcss.com), [Vite](https://vite.dev), [React](https://react.dev) | Styling, build, runtime | MIT | npm dependencies |

Lieflat Charts is licensed for noncommercial use only. Commercial use of the chart code, here or in anything built from `site/`, needs a licence from its author: see <https://lieflat.work/skills/charts/#pricing>.

The Agent Network wordmark and the ANET smiley are marks of Agent Network / ANet Research. The AutoDL logo belongs to AutoDL.
