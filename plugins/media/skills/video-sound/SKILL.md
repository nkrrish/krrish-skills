---
name: video-sound
description: Find, check and place sound effects (and music) for any video - Instagram Reels, YouTube Shorts, TikTok, long-form YouTube, motion graphics, screen recordings. Use when a video needs sound effects, whooshes, clicks, pops, impacts, ambience or background music, when sounds feel wrong, generic or out of sync, or when a scheduled video routine adds sound. Picks free CC0 sounds by listening to them with a local audio model instead of trusting file names, puts them on the exact frame under the voice, and checks the finished export.
---

# Video sound: find, pick, place, check

You cannot hear. A file called `whoosh.mp3` can be a bubble pop. So never choose a sound by its name alone, and never tell the user a sound is good: say what was measured and which seconds to listen to.

The work is split between tools that each do one part well. This skill is the order to use them in.

| Part | Tool | Needed? |
| --- | --- | --- |
| Find free sounds | `scripts/openverse_sfx.py` (Openverse, CC0 only, no key) | Included |
| Hear and make sounds | [Earshot](https://github.com/Leonxlnx/earshot) | Yes, for steps 3 and 5 |
| Place on the frame, keep voice and music | [Real SFX](https://github.com/Clipwing/skills/tree/main/skills/real-sfx) | Only for finished MP4s; a project with its own audio tracks doesn't need it |

## Step 0: what is installed

```bash
python3 scripts/check_tools.py
```

It prints where each tool is and what to run for a missing one. Installing is the user's decision (Earshot's listening models take about 2.2 GB): show them the command from `references/setup.md` and ask. Without Earshot you can still place sounds, but say plainly that nobody has checked what they sound like.

## Step 1: moments

List each moment that deserves a sound, with its time and what is on screen. Read times from the project timeline or cue list if there is one, otherwise look at frames. Automatic scene detection only gives candidates.

- Every sound comes from something the viewer sees: a cut that travels, an object that lands, a number that locks, a click.
- If a moment doesn't need a sound, leave it silent. Most moments don't.
- Two moments under 0.5 s apart: keep the stronger one. Typing and other deliberate runs are the exception.

## Step 2: candidates

Look in the project's or user's own sound library first. Nothing fits? Get three per moment:

```bash
python3 scripts/openverse_sfx.py "camera shutter" --out audio/candidates --n 3 --max-sec 2
```

Search for the real thing ("wet slap", "coin on wood"), not the feeling ("impactful"). The script takes CC0 only and logs each file in `credits.txt`. Openverse allows 20 searches a minute and 200 a day without a key, so reuse what you already downloaded.

Still nothing: `earshot make "a heavy wooden door closing" -o door.wav`.

Music: see `references/music-and-licences.md`.

## Step 3: pick by listening

Rank the candidates against what is on screen, in one call per moment:

```bash
earshot rank "a camera shutter click" audio/candidates/camera-shutter-*.mp3
```

Use a `strong` match, and read its "sounds most like" note too: in a test, one of three door knocks ranked strong but sounded most like a kick drum. Take the one where both agree. `plausible` is fine for a quiet background sound. Nothing better than weak: search other words or make one, then rank again. Rank sounds you made too.

Vary repeats: four pops in a row need different pops, or small pitch and level changes.

## Step 4: place

- **The project has its own audio tracks** (HyperFrames, Remotion, an editor timeline): add the files there at the moment's time, so the next render keeps them.
- **A finished MP4:** use Real SFX with the exact files you picked (`"file"` in its cue sheet), and `--voice-safe` whenever someone speaks. Don't rely on its automatic picks without ranking them.
- **Neither:** use the ffmpeg recipe in `references/setup.md`.

Levels: voice first, then effects, then music. A sound's loudest point goes on the contact frame, not the start of the file. Keep the original video; write a new file.

## Step 5: check the export

```bash
earshot timeline final.mp4
ffmpeg -hide_banner -nostats -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -14
```

Fix any label that doesn't match the screen and anything far from its frame. Final loudness near -14 LUFS for YouTube, Shorts and Reels, true peak at or below -1 dBTP, unless the project sets its own target. A cut with no sound is not a fault.

## Step 6: hand over

The video, `credits.txt`, and at most five timestamps to check on headphones. Say which sounds were only `plausible`.

## In a scheduled routine (nobody watching)

1. The project's own sound rules, levels and experiments win over this skill.
2. Run `check_tools.py` first. If a tool is missing or fails, carry on with the project's usual sound and say so in the report. Never install anything and never hold up a post because of effects.
3. Start with sounds that already passed in earlier videos: keep them in one library folder with a `checked.md` (file, what Earshot heard, credit line). Only search for moments it doesn't cover.
4. Listening is heavy: each command loads about 2 GB of models (20 to 40 s on a free machine, many minutes next to a render). Never run it while anything is rendering, put many files in one call, and give each command 5 minutes. If it runs over, stop it, use only sounds already checked, and say so in the report.
5. Two search rounds per moment, then leave it silent.
6. If step 5 fails twice, use the version without the new effects.

## Checklist

- [ ] Every sound matches something on screen
- [ ] Every sound was ranked, not picked by name
- [ ] Voice is clear over everything; nothing repeats identically
- [ ] `earshot timeline` and loudness checked on the final export, not on a draft
- [ ] Every downloaded file is in `credits.txt`; nothing non-commercial or no-derivatives
