---
name: video
description: Plan and make a video in Mabar (replicate a reference, create a new one, or edit an existing video).
---
# Make a video

One Mabar project is one video, and the shot is the unit of work. The person has four goals; ask Mabar for the route (`mabar-agent timeline production route <project> --goal <goal>`, read its `--help` first) and follow it:

| Goal | What happens |
| --- | --- |
| `research` | Analyze a reference and save what it teaches (`research` skill). No video is made. |
| `replicate` | Copy a reference video, including its style. Analyze the reference first. Keep every unrequested style, timing and structure; list in the brief (`replaced`) only the parts the person wants different, and replace only authorized product, script, character or brand details. |
| `create` | A new video from the person's goal. Look up what the research library already holds first; it is not required. Use data-backed patterns without treating correlations as causes. |
| `edit` | Edit accepted shots or a video from elsewhere in HyperFrames. Never generates. |

There is no separate goal for adapting, recommending, reviewing, repairing, delivering or publishing: those are steps inside the routes above, and publishing waits until upload is wired. Mabar has no budget and no locked scope; a brief holds the goal, the request, aspect ratio, duration and platform.

## Shots

- Write a compact plan for every shot that is generated. A full storyboard is only for complex shots and is not automatically a generation reference.
- **Use what already exists first.** When the product's own photo, a clip or a video from elsewhere meets a shot's purpose, plan that shot with `"source": "asset"`, record the file once with its checksum and location, and accept it. An asset shot is never sent to Flow.
- Generate the other shots with the `flow` skill, choosing a path per shot:
  1. **Start frame, then video in frame mode**: little camera movement (monologue, simple review, simple unboxing).
  2. **Omni Flash with the reference video**: test first. Until it has passed a real test, replicate with path 1 or 3.
  3. **Reference-to-video (R2V)**: many actions, characters or camera angles. Give each reference one clear role.
- **One Flow project serves one video.** Never reuse a Flow project from another video or mix videos in one; on another account, make a new Flow project there for the remaining shots of this video.
- Redo only the shots whose review failed or went stale, or the ones the person names; leave the rest untouched.

## Finish

Check each shot against the stored product photos and character references, then assemble, caption and render with the `edit` skill and review the whole video. For a replica, compare the final output with the reference on the preserved dimensions and say where it deviates. Use lawful assets and factual product claims. Deliver files to the project folder; publish only when the person explicitly asks.

Use the `research` skill to analyze a reference or collect data, `product` for stored product data and photos, `flow` to generate media and `edit` to assemble and render.
