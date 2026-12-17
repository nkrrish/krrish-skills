# Music and licences

## Finding free music

Openverse also indexes Jamendo and Freesound music, no key needed:

```bash
curl -s -A "openverse-client/1.0" \
"https://api.openverse.org/v1/audio/?q=dark+ambient&category=music&license=cc0,by&page_size=20"
```

Each result has `url` (the file), `duration` in milliseconds, `license`, `creator`, `foreign_landing_url` and a ready `attribution` line. Rank tracks by mood with `earshot rank "slow tense synth music without vocals" a.mp3 b.mp3 c.mp3`.

Music sits under the voice: start about 18 to 22 dB below it, duck it while someone speaks, and end it on purpose instead of cutting it off.

## Licences

| Licence | Monetised video? | What to do |
| --- | --- | --- |
| CC0, public domain | Yes | Nothing required; keep the source in `credits.txt` |
| CC BY | Yes | Paste the `attribution` line into the description |
| CC BY-SA | With care | Attribution, and an adapted work may have to carry the same licence |
| Any NC | No | Monetised channels are commercial |
| Any ND | No | Putting it under a video counts as adapting it |

Openverse reports what the source site says and doesn't guarantee it, so check the source page for a track you'll rely on. A CC0 track can still get an automatic Content ID claim: the source link in `credits.txt` is what you need to dispute it.
