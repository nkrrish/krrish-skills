---
name: youtube-long-form
description: Plan, package, script and publish a long-form (16:9) YouTube video. Use when picking a video idea, checking that a topic has demand, writing titles and thumbnails, writing the opening, structuring sections and transitions, adding a CTA or sponsor, or deciding what to make next from a video's results. For channel-level strategy (positioning, brand, metrics, sponsorship pricing), use youtube-channel-strategy.
---

# Long-form YouTube video

One video, from idea to the next decision. Every step serves one goal: **the right viewer clicks, then feels satisfied**. YouTube compares that against the other videos the viewer could have picked, then shows the winner to more people like them. Watch time is how satisfaction shows up; you earn it by keeping the packaging's promise, not by adding edits.

For hook and story-loop craft in depth, use `video-storytelling` if available. For positioning, brand and money, use `youtube-channel-strategy`.

Sources: The Studio (MKBHD's team), *How To Start A Million Subscriber YouTube Channel*; Jake Trinder, *The Most Valuable YouTube Training You'll Ever Watch*; fifteen short-form creator reels (see the plugin README). Lines marked *(adapted)* apply a short-form rule to long-form video; the sources don't state them for long-form directly.

## 1. Idea: prove demand before filming

Answer before recording: **what evidence says the viewers I want already choose to watch this subject on YouTube?**

- **Outliers:** videos with far more views than their channel's average (for example 300k on a channel that averages 2k). Something in the topic, title wording or thumbnail matched hidden demand. Extensions such as vidIQ show an outlier score. Don't copy one-for-one. Work out why it worked, then adapt it: use it as a doorway into your own angle, or invert it ("I'm begging you to read fiction" → "…to write nonfiction").
- **Trends:** take a big topic everyone is talking about and narrow it into your niche ("I took Charlie Puth's AI music class", not "I made AI music").
- **Demand map** (hand this to an assistant or an AI agent):
  1. Get an AI-generated seed list of search terms for the niche.
  2. Search each term on YouTube and log every outlier.
  3. Open each outlier's channel and log its other outliers.
  4. Follow the recommendations from there; when a branch runs dry, go back and take the next one.
  5. Keep everything in one research sheet.
- **Awareness level:** viewers want the outcome before they understand your mechanism. Frame an unfamiliar mechanism around the outcome they already want ("If you don't understand insulin, you don't understand fat loss").
- **Check the losers too.** For any format, count the videos that used it and flopped, and why. Only studying winners proves any bad idea.
- **One outlier is a clue, not proof.** Look for repeated evidence before building around it.

## 2. Packaging: one promise in title and thumbnail

A viewer sees about 20 videos and clicks one. The title and thumbnail make one promise together. Use a proven format only once you understand why it works for *this* audience; a MrBeast-style "$1 vs $10,000" frame doesn't fit a business audience.

| Title format | Why it gets the click |
| --- | --- |
| How to [result] so fast it feels like cheating | A wanted result, faster than expected |
| If you don't understand [mechanism], you don't understand [outcome] | Makes the unfamiliar mechanism the reason to click |
| The new rules of [X] | Something changed; they're behind |
| Brutally honest advice about [X] in [N] minutes | Candour plus a short time cost |
| If I started [X] in [year], I'd do this | A fresh start from an expert |
| The new era of [X] has just begun | A shift they haven't noticed |
| [X] is about to change forever, and nobody realizes | Urgency plus insider knowledge |
| I [did a huge amount of X] and learned this | Earned authority; needs a 20–40 point body |
| Speedrunning [X] from zero to [first result] | Raw, show-everything proof |
| I [bought / made / found / built / spent / became / survived / beat / learned] [specific, odd object] | It already happened, so they want the result |
| Is it possible to [hard thing] [with a constraint]? | The only way to know is to watch |
| I went from [this] to [this] | The gap between the two is the story |
| Never [X] / Stop [X] | Fear of already making the mistake |
| [Thing]? [Verdict]. (a tier list: really matters / doesn't matter / hurts) | The viewer guesses each verdict first |
| 10 out of 10 [tips], but it gets increasingly more [advanced] | Each item promises to beat the last |

**First-person titles** work when the object is specific: "I Bought 15 Faulty PS5s... Did I Make a Profit?" (4.3M views), "I Spent 100 Hours Inside The Pyramids!" (276M), "I Built a SECRET Room in a Mall!" (51M). Those are entertainment channels. For a teaching or business channel keep the verb and swap in an object your viewer cares about, and only use things that really happened. The other verbs, with examples, are in the `video-storytelling` hook library.

**Strengthen a flat title** one ingredient at a time: basic → + bold claim → + solution → + number → + proof *(adapted)*. Stop before it gets long; the thumbnail can carry one of the ingredients.

**Thumbnail** (read before the title, so it must work at a glance). Pick the one or two that fit; all of them in one image is clutter:

- the problem and the outcome visible instantly (a before/after)
- high-contrast text (white on a red block over a dark background)
- the viewer's own demographic in the image
- an authority cue (a doctor in scrubs)
- tested beside real competing videos in a feed mock-up: ask honest people "would you click this one?"

**Align them:** the thumbnail text, the title and the first spoken sentence should say the same thing in different words. If the opening shot contradicts the thumbnail, the viewer is confused and leaves *(adapted)*. Thumbnail text gets scanned first, so spend the most time on those few words.

**Remix:** a title format from one outlier plus a thumbnail format from another often beats both.

**Breadth:** go as broad as possible without making it less clear to your core viewer that the video is for them. Specific packaging costs reach; pay that price when it makes the right person feel understood.

## 3. Opening: Triple Hook, then Promise, Proof, Plan

1. **Triple Hook** (first sentences): Context (the topic, matching the packaging) → Lean (stat, pain, benefit or shock) → Contrarian Snapback. Add an open loop teasing the best part, and put that part last.
2. **Second line:** the drop comes right after the hook, so follow it with a curiosity gap, then an attention anchor that makes leaving cost something ("…and they may have access to your email. Here's how to check if yours was too") *(adapted)*. Real stakes only.
3. **Promise:** restate exactly what they clicked for.
4. **Proof:** your unfair edge in one sentence. Write it once and reuse it in every video.
5. **Plan:** list what the video covers so they commit ("set up campaigns, navigate Ads Manager, find winning creative"). For podcasts, a spoiler intro does this job.

**Keep the whole opening to about 30 seconds (roughly 75 words).** YouTube reports how many viewers are left at 30 seconds, so that is the mark to beat. If it runs over, merge: the hook can already be the promise, and promise and plan fit in one sentence. Name the topics in the plan but not the best point; say only that it comes last.

**Match the packaging's register.** A raw thumbnail promises a raw video; a polished summary would break that promise.

## 4. Body

- **Each section is one Dopamine Loop:** Stakes → Big Question → Head Fake → Re-hook into the next section *(adapted)*. In a practical list, don't force a head fake; a verdict the viewer wouldn't guess does the job.
- **Re-hook on a clock.** Attention drains like an hourglass. One creator puts it at about 25 seconds for short-form. Long-form viewers chose to be there, so use it as a guide: re-hook as the opening ends, at every section change, and before any slow stretch *(adapted)*. A re-hook is one sentence that moves from what they came for to a second interesting thing in the same topic.
- **No dead-end lines.** In scripted parts, each line answers one question and opens the next *(adapted)*.
- **Proof on screen** for every claim.
- **Edits must earn their place.** A visual that doesn't clarify, prove or help the viewer follow is just movement. Don't chase every retention dip. "Don't be boring, but don't be insulting."
- **Sound earns its place too.** Effects only for things the viewer sees happen, always under the voice, and silence where nothing happens. Use the `media:video-sound` skill if it is installed (`/plugin install media@krrish-skills`): it finds free CC0 sounds, checks them with a local listening model instead of trusting file names, and checks the export.
- **Script only what needs it.** Script entertainment-style talking heads, where open loops and transitions decide retention. Give screen recordings, challenges and expert explainers a sharp structure instead of a word-for-word script.
- **Copy structure, not just titles.** "I made 300 YouTube videos and learned this" worked because of its 20–40 point body.
- **Plan Shorts before filming.** Build in setups and payoffs under a minute that can be clipped. A long video can't simply be chopped into Shorts afterwards.

## 5. CTA: give, don't take

The CTA is the most useful next step, not "value, value, value, then by the way…".

- **Test:** would an unbiased expert still include this because it makes the video better? If not, cut it.
- **A product can be the video's tool** (a sponsor's pre-warmed email domains beating a 10-hour challenge).
- **A service or course can extend the lesson:** give away the thing the viewer needs next as a free opt-in (a winning-ads library, a KPI scorecard sheet).
- **Only after the value.**

## 6. After publishing: data says what's next

- **Read the retention graph by position** *(adapted)*: a drop in the first seconds means the opening doesn't match the packaging; a drop at the end of the hook means a weak second line; a later cliff needs a re-hook before it.
- **Double down by keeping why it worked.** Ask why the video won (topic? format? the creator's thesis?), then find a genuinely new way to use the same signal. Invent your own format from the same psychology. "The new era of X has just begun" was invented from the "new rules of" shift formats.
- **Business channels:** diagnose views → leads → qualified calls → customers → revenue, and fix the stage with the biggest drop.
- **Beware off-topic hits.** A viral video for the wrong audience brings viewers who ignore everything you post next. The channel is one campaign for one core viewer.
- **Research is a hypothesis;** the market votes after you publish.

## 7. What matters, what doesn't

| Factor | Verdict |
| --- | --- |
| A proven idea and format | Really matters |
| Packaging (title and thumbnail) | Really matters |
| Opening that keeps the promise | Really matters |
| Viewer satisfaction / watch time | Really matters |
| A CTA that gives | Really matters |
| Engagement per video | Matters more than subscriber count |
| Uploading every day | Not required: upload as often as you can sustain at quality |
| Upload time, hashtags | Minor: don't plan around them |
| Fancy editing | Doesn't matter: clarity does |
| Paid "promote" buttons | Unproven either way: don't use them to rescue a weak video |

## Workflow

1. Get the topic, the core viewer, and the channel's goal.
2. **Demand check:** list 3–10 outliers supporting the subject, plus the flops that used the same format. If you can't research now, mark the demand as unchecked and the packaging as provisional. If you looked and found no evidence, change the subject or bridge it to an outcome viewers already want.
3. Write 5 title + thumbnail pairs from proven formats. Say why each works for this audience, and recommend one.
4. Write the opening: Triple Hook, second line, then Promise, Proof, Plan. Check it against the thumbnail and title.
5. Outline the sections as loops and write the re-hook sentence for each transition. Put the strongest point last and tease it early.
6. Draft the script (or structure) with on-screen proof per beat, and mark the moments that can be clipped as Shorts.
7. Write the CTA as a give.
8. Give the publish plan and what data to check afterwards.
9. Run the checklist.

## Output format

```
CORE VIEWER / GOAL / AWARENESS LEVEL
DEMAND EVIDENCE   outliers (+ flops) with links and view multiples
PACKAGING         5 title + thumbnail pairs, recommended one, why it fits
OPENING           Context | Lean | Snapback | Open loop | Gap | Anchor | Promise | Proof | Plan
SECTION n         Stakes | Question | Head fake | Proof on screen | Re-hook
SHORTS            clip-able setups and payoffs
CTA               the give, and why an unbiased expert would include it
AFTER PUBLISH     what to check, and the double-down hypothesis
```

## Checklist

- [ ] Demand proven with repeated outliers; failures checked
- [ ] Title + thumbnail make one clear promise to the core viewer
- [ ] Thumbnail text, title, first sentence and first shot agree
- [ ] Opening keeps that promise in about 30 seconds: Triple Hook, second line, Promise, Proof, Plan
- [ ] Every section is a loop; every transition re-hooks; best point last
- [ ] The second line has a gap and an anchor; every stake and number is true
- [ ] Every claim has proof on screen; no decorative edits
- [ ] Effects match the picture and stay under the voice
- [ ] Shorts moments planned before filming
- [ ] CTA gives, and comes after the value
- [ ] No decisions driven by upload time, hashtags, sub count or paid boosts
