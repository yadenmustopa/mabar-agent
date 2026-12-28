---
name: research
description: Research videos and winning patterns, and analyze or break down a supplied video (shots, timing, audio, on-screen text) with REA Video in Mabar.
---
# Research and video analysis

Collect authorized data with source URL, publication platform, target platform(s), niche, language, market, objective, publication date and observation timestamp. Keep per-post metric snapshots and null for unknown. Compare comparable cohorts including non-winning videos; report sample size and limitations. Do not infer platform ranking algorithms or retention from narrative or impressions. Save reusable evidence and knowledge to the authenticated registry if available.

## Video breakdown with REA Video

Mabar's video research uses the open source [REA Video](https://github.com/JuneYaooo/rea-video) (Apache-2.0) to measure shots, timings and audio. You judge the creative side yourself from the frames it extracts. **No AI API key or paid service is needed.** A vision model is optional: do not configure one, or send footage to a provider, unless the user asks.

### Install once

Needs Python 3.10 or newer, and `ffmpeg` and `ffprobe` on `PATH`. Ask the user before installing anything.

Do **not** run `pip install rea-video`: the PyPI package with that name is a different project. Install from the source repository into its own environment, pinned to the version this guide was checked with:

```sh
python3 -m venv ~/.local/share/mabar/rea-video
~/.local/share/mabar/rea-video/bin/pip install "git+https://github.com/JuneYaooo/rea-video.git@301a8ebb31924b4aa743a5ec921932fbc2b6eaaf"
~/.local/share/mabar/rea-video/bin/rea-video --help
```

On Windows the program is `Scripts\rea-video.exe` inside the environment. Call it by its full path, or add that folder to `PATH`. Optional extras add caption reading (`[ocr]`) and local speech transcription (`[asr]`, which downloads a model on first use).

### Break down a video

```sh
rea-video decompose video.mp4 -o out/video --no-vlm --lang en
rea-video review out/video
```

`review` writes `review_tasks.json` (what to look at and how) and `review_answers.json`. Look at the frames, fill in the shots you actually saw, leave the others empty, then merge:

```sh
rea-video apply-review out/video --by <your agent name>
```

### Turn it into a Mabar analysis

Write `review.json` with what you saw. The dimension keys are `audience_positioning`, `creative_concept`, `scriptwriting`, `narrative_storytelling`, `psychology_attention`, `casting_character`, `lighting_art_direction` and `distribution_cta`. Each one you include needs a `summary`; leave out what the footage does not show.

```json
{
  "reviewer": "claude",
  "dimensions": {
    "creative_concept": {"observation_type": "inferred", "summary": "..."}
  },
  "narrative_curve_points": [{"at_ms": 0, "intensity": 30, "reason": "..."}],
  "knowledge_projection": {"reusable_patterns": [], "variation_boundaries": [], "anti_copy_rules": [], "retrieval_tags": []}
}
```

```sh
mabar-agent research analysis from-rea --package out/video --video video.mp4 \
  --reference-id <reference number> --source-url <url> --platform <platform> \
  --review-file review.json --output analysis.json
```

This conversion is local. Saving to the Research Library needs Mabar Desktop running, in this order (read `--help` of each command first):

1. `research source add --url <url> --broker` gives the reference number.
2. `research source select`, then `research analysis create`, which gives the analysis id.
3. `research analysis from-rea ... --analysis-id <id>` as above.
4. `research analysis ingest --analysis-id <id> --request-file analysis.json`.

## Understand a supplied video

Use managed REA Video for shot detection, transcript, OCR, audio and visual evidence; use HyperFrames Measure for precise timing and geometry where supported. Start with VIDEO.md card/overview, then timeline and selected shot evidence. Separate measured, observed, inferred and unknown facts. Review actual visual evidence for uncertain shots. Narrative markers and emotional intensity are interpretations; retention requires measured audience data. Store original analysis and engine/config versions.

To reproduce or adapt the video afterwards, use the `video` skill.
