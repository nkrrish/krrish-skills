#!/usr/bin/env python3
"""Show which of the video-sound tools are installed, and where.

  check_tools.py [--json]

Exit 0: everything found. Exit 1: something is missing (named in the output).
Starts no model and installs nothing.
"""
import json, os, shutil, subprocess, sys
from pathlib import Path

HOME = Path.home()


def has_filters(ffmpeg):
    """Real SFX draws text on its review frames and shifts pitch."""
    try:
        out = subprocess.run([ffmpeg, "-hide_banner", "-filters"], capture_output=True, text=True, timeout=30).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    names = {line.split()[1] for line in out.splitlines() if len(line.split()) > 2}
    return {"drawtext", "rubberband"} <= names if "volume" in names else None


def find_ffmpeg():
    """(a working ffmpeg, one that also has Real SFX's filters)"""
    options = [shutil.which("ffmpeg"), "/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg", "/usr/local/opt/ffmpeg-full/bin/ffmpeg"]
    works = full = None
    for f in options:
        if not f or not os.path.isfile(f):
            continue
        state = has_filters(f)
        if state is not None:
            works = works or f
        if state:
            full = full or f
    return works, full


def find_real_sfx():
    places = [Path.cwd() / ".claude/skills/real-sfx", HOME / ".claude/skills/real-sfx", HOME / ".agents/skills/real-sfx"]
    places += sorted((HOME / ".claude/plugins/cache").glob("*/*/*/skills/real-sfx"))
    for p in places:
        if (p / "scripts/mix.py").is_file():
            return str(p)
    return None


def main():
    if any(a not in ("--json",) for a in sys.argv[1:]):
        print(__doc__)
        return 0 if {"-h", "--help"} & set(sys.argv[1:]) else 2
    works, full = find_ffmpeg()
    sfx = find_real_sfx()
    venv = Path(sfx) / "vendor/venv/bin/python" if sfx else None
    r = {
        "ffmpeg": works,
        "earshot": shutil.which("earshot") or next((str(p) for p in [HOME / ".local/bin/earshot"] if p.is_file()), None),
        "real_sfx": sfx,
        "real_sfx_python": (str(venv) if venv.is_file() else sys.executable) if sfx else None,
        "real_sfx_ffmpeg": full,
    }
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
    else:
        notes = {
            "ffmpeg": "needed for everything: install ffmpeg",
            "earshot": "hears and makes sounds: see references/setup.md",
            "real_sfx": "only for finished MP4s: see references/setup.md",
            "real_sfx_python": "comes with Real SFX",
            "real_sfx_ffmpeg": "an ffmpeg with drawtext and rubberband, for Real SFX only",
        }
        for k, v in r.items():
            print(f"{'ok     ' if v else 'MISSING'}  {k:16} {v or notes[k]}")
    return 0 if all(r.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
