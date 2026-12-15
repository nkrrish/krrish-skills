# video — hooks, story loops and posting rules

Four skills for videos that hold watch time, decoded from seven creator reels and two long
YouTube trainings on hooks, storytelling, packaging, posting and channel strategy.

| Skill | Use it for |
| --- | --- |
| `video-storytelling` | Hooks (Triple Hook), story structure (Dopamine Loop), making boring topics feel new, keeping the packaging's promise. Platform-neutral core. |
| `short-form-video` | Instagram Reels, YouTube Shorts, TikTok: script, 9:16 safe zones, trial reels, what to do and avoid when posting. |
| `youtube-long-form` | One 16:9 video from idea to next decision: demand research, title and thumbnail formats, Promise-Proof-Plan opening, sections as loops, CTAs that give, doubling down from data. |
| `youtube-channel-strategy` | The channel as a whole: whether to start, positioning, format, brand, metrics by goal, sponsors and CPM pricing. |

The skills mention each other, but each one also works alone. They ship checklists and fixed
output formats, not measuring tools: every script comes back with each line labelled by the
step it serves, so a missing step is visible.

## Install

```bash
/plugin marketplace add nkrrish/krrish-skills
/plugin install video@krrish-skills
```

Without the marketplace, copy the skill folders into `~/.claude/skills/`:

```bash
cp -R plugins/video/skills/* ~/.claude/skills/
```

**Claude apps (claude.ai / desktop):** zip each skill folder on its own (the zip holds the
folder with `SKILL.md` inside) and upload it under Settings → Capabilities → Skills.

**Other agent systems:** each `SKILL.md` is the Agent Skills format: YAML front matter
(`name`, `description`) and plain Markdown. Put the folders where that agent loads skills from,
or paste a `SKILL.md` body into its system prompt or `AGENTS.md`.

## Sources

- The Studio (MKBHD team): How To Start A Million Subscriber YouTube Channel – https://youtu.be/Puny-2wkMZA
- Jake Trinder: The Most Valuable YouTube Training You'll Ever Watch – https://youtu.be/Ar2DXQorEm4
- Many (many.talks.biz): Dopamine Loop – https://www.instagram.com/reels/Dgh0T2_KxNa/
- Kallaway: Triple Hook – https://www.instagram.com/share/BAZv05RDt9
- Robert McKeaveney: 9:16 layout template – https://www.instagram.com/share/F1g2_LAUd
- Loa Vert (artgrowthclub): hashtags, Duplicate + trial reel – https://www.instagram.com/share/BCOxGIaamy
- Robert McKeaveney: 10 strategies, increasingly niche – https://www.instagram.com/share/I1bBgZKc-
- Quinn Tests AI: Illusion of Novelty – https://www.instagram.com/share/FTgybuVIj
- Robert McKeaveney: Really matters / doesn't matter / hurts – https://www.instagram.com/share/HV6dJp5XY

Studies the creators cite (Science, Neuron), platform claims (hashtags, paid promotion, the
3-in-a-row momentum rule) and money figures (CPM ranges, manager fees) are reported as the
creators stated them and were not independently verified. Lines marked *(adapted)* in `youtube-long-form` apply a short-form rule to long-form
video; the reels do not state them for long-form.
