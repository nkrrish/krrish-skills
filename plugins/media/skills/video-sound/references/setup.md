# Setup

Everything here is free and runs on your own computer. Earshot and Real SFX are separate projects by other people: install them from their own pages so you always get their current version.

## Earshot (hears and makes sounds)

By Leonxlnx, MIT: https://github.com/Leonxlnx/earshot. The `earshot` package on PyPI is a different project, so install from GitHub:

```bash
uv tool install "earshot[listen] @ git+https://github.com/Leonxlnx/earshot"   # or: pip install "..."
earshot doctor
```

The first listening command downloads two open models (about 1.1 GB to download, 2.2 GB on disk). Its repo also has a skill with the full command guide; copy it to `~/.claude/skills/earshot/` if you want Claude to know every command.

## Real SFX (puts sounds into a finished video)

By Clipwing: https://github.com/Clipwing/skills/tree/main/skills/real-sfx

```bash
git clone https://github.com/Clipwing/skills.git clipwing-skills
mkdir -p ~/.claude/skills && cp -R clipwing-skills/skills/real-sfx ~/.claude/skills/
```

Then follow its README. It ships 78 CC0 interface sounds; whooshes, hits and foley come from your own library, or from `openverse_sfx.py`.

It needs an ffmpeg with the `drawtext` and `rubberband` filters. On a Mac:

```bash
brew install ffmpeg-full
```

`ffmpeg-full` installs next to the normal ffmpeg without replacing it, so put it first in PATH only for Real SFX: `export PATH="$(brew --prefix ffmpeg-full)/bin:$PATH"`. If your normal ffmpeg stops starting afterwards (a shared library was upgraded), run `brew upgrade ffmpeg`.

Real SFX in short: write a cue sheet, then

```bash
python scripts/mix.py /abs/cues.json --out /abs/video_sfx.mp4 --plan        # what goes where
python scripts/mix.py /abs/cues.json --out /abs/video_sfx.mp4 --voice-safe
```

## Only ffmpeg

Two sounds, 1.20 s and 3.45 s into a video that already has audio:

```bash
ffmpeg -i video.mp4 -i whoosh.mp3 -i click.mp3 -filter_complex \
"[1:a]volume=-8dB,adelay=1200:all=1[a];[2:a]volume=-12dB,adelay=3450:all=1[b];\
[0:a][a][b]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.89:level=false[out]" \
-map 0:v -map "[out]" -c:v copy -c:a aac -b:a 192k video_sfx.mp4
```

`normalize=0` matters: without it ffmpeg turns the voice down as you add sounds. If the loud part of a file comes 80 ms in, subtract 80 from its delay.
