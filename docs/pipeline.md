# The pipeline

How a title goes from a script to a release. Every command runs from the repository root. Scripts read `tools/config.json` (copy `tools/config.example.json`, fill in your keys; the file is git-ignored and must never be committed).

Requirements: Python 3.10+ with `requests`, `Pillow` and `numpy`; `ffmpeg` on the path for editing.

## 1. Script

One JSON file per title in `series/`. `series/bible.md` holds the world, the characters and the prompt conventions. Each shot has:

| Field | Meaning |
|---|---|
| `id`, `dur`, `type` | Shot id (`s01`), length in seconds (6 to 15), kind (`verite`, `interview`, `macro`, `establishing`) |
| `frame` | Prompt for the storyboard frame, the opening image of the shot |
| `video`, `dialogue`, `vo` | What happens, the spoken lines, an optional narration line |
| `refs` | Reference images this shot may draw on (keys of `refs/refs.json`) |
| `tpl` | Template fields for the video prompt: summary, blocking, camera, start, middle, end, mood, focus, soundscape |

## 2. Storyboard frames

```bash
python tools/pipeline.py frames 1 --only s01,s02
```

Writes `episodes/ep01/storyboard/`. Existing frames are skipped; `--force` redraws.

## 3. Video takes

```bash
python tools/pipeline.py videos 1 --takes a,b --dry     # print prompts and inputs only
python tools/pipeline.py videos 1 --takes a,b
python tools/pipeline.py status
```

Each take is submitted with the storyboard frame plus a random subset of the shot's reference images, two to five images in total. The seed and the subset are derived from the title, the shot and the take letter, so a rerun submits the same request. Every submission is written to `episodes/ep01/tasks/` (prompt, seed, images, task id, cost) and to a ledger; `status` adds the ledger up and the pipeline refuses to submit past `budget_cny`.

Two environment switches change the look: `SHARP=1` asks for a crisp subject and removes the mockumentary focus hunting; `CINE=1` switches the frame style and the video style line to the cinema look used by *未熄* v3.

## 4. Check the audio

```bash
python tools/qc_episode.py 1
```

Transcribes every take, compares it with the scripted line and flags takes where music was heard. The prompts ask for no music, but roughly one take in five still has some.

## 5. Cut

```bash
python tools/edit_film.py 1 release/ep01.mp4 --end release/end.png
EP=ep14 python tools/edit_film2.py release/film.mp4 --vo --music --scope --subs --title release/title.png --end release/end.png
```

The editor picks the best checked take of each shot (or the one named in `film/cut_<EP>.json`), trims any cut the model put inside a clip, levels dialogue and ambience, and writes an `.srt` and an edit list next to the output. `--vo` mixes narration, `--music` lays the score from `film/cues.json` and ducks it under speech, `--scope` letterboxes to 2.39:1, `--subs` embeds a subtitle track.

## 6. Narration and score

```bash
python tools/gen_vo.py ep14        # one IndexTTS2 line per `vo` field, voice cloned from film/vo/_voice_ref.wav
python tools/gen_bgm.py --n 2      # film musicians with the video model and keep the native audio
python tools/make_loops.py         # 15-second stems into 12-second seamless loops
```

There is no music model in the stack. The score is made by generating a clip of a performance (a cellist, a choir, a music box) and extracting its audio track, then cross-fading the tail into the head.

## 7. Compare two workflows

```bash
python tools/ab_workflow.py minimax_h3_zm_u24 ep14 s05,s41     # resubmit existing takes, byte-identical, to another workflow
python tools/ab_measure.py lab/zm_u24 ep14                      # stream facts and per-frame sharpness for each pair
```

## 8. Publish

Cuts go to GitHub Releases, not into Git history. Raw clips, storyboards and prompts go into `episodes/<id>/` with `tools/export_repo.py`. The site is built and published with `site/scripts/deploy.sh`: see [`site/README.md`](../site/README.md).
