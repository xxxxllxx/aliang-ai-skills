# Production defaults

Use these as workflow defaults. A current request always overrides them.

## Content and pacing

- Primary content: Chinese educational, business, product, operations, sales, and knowledge-explainer short videos.
- Typical audience: business owners, operators, sales teams, creators, and practitioners.
- Default duration: 60-120 seconds.
- Default canvas: 9:16, 1080 x 1920, 30 fps.
- Spoken tone: practical peer-to-peer explanation, direct but not aggressive, with no exaggerated hype.

## Script pattern

Use 6-8 semantic scenes when the content supports it:

1. Contrarian hook or costly mistake.
2. Observable symptoms or signals.
3. Root-cause breakdown.
4. Process, funnel, or three-part method.
5. Table, checklist, or record template.
6. Conversation example or sales wording.
7. Immediate action step.
8. Concise ending card or CTA.

Do not force all eight forms into every topic. Keep only scenes that advance understanding.

## Visual direction

- Use a course-style Motion Graphic explainer rather than a stock-footage montage.
- Prefer diagrams, directional flow, data contrast, field-by-field tables, chat bubbles, and annotated examples.
- Keep one palette, typography system, spacing logic, and motion tone across scenes.
- Avoid generic purple-blue gradients, glass UI, repeated floating cards, decorative glow, and motion that does not explain content.
- Design for phone viewing. Use natural wrapping and reserve space for plausible longer editable text.
- Verify the opening hook, every dense diagram, table, or chat scene, and the ending card at a settled frame.

## Voice preference

- Default provider: `doubao`.
- Recommended default voice: `yunzhou` (云舟).
- Suggested performance direction: `像有经验的同行，在给朋友复盘。自然、生活化、克制，不要播音腔，不要机械腔；重点句稍微加重，句间保留自然停顿。`
- Keep speed near natural speech; adjust only enough to meet the approved duration without sounding rushed.
- Use another voice when the current user explicitly requests it.
- Name generated narration clearly, for example `精简配音-<主题>-yunzhou`.

## Timeline and audio

- Narration: A1.
- Background music: A2.
- Keep BGM obviously below speech; if gain controls are available, start roughly 15-20 dB below the voice and verify by listening.
- Fade BGM over the final second.
- Make visuals cover the narration from start to finish. Never leave speech over a black canvas.

## Captions

- Use sentence-level Simplified Chinese captions.
- Style: white text with a dark outline or shadow.
- Position: bottom safe zone.
- Limit: no more than 14 Chinese characters per line by default.
- Avoid broken phrases, orphan punctuation, clipped lines, and overlap with charts or chat examples.

## Local delivery

- Use an absolute destination supplied by the user whenever one is given.
- Otherwise deliver to `~/Downloads`.
- Default filename: `YYYY-MM-DD-<topic>.mp4`.
- Never overwrite an existing file without first establishing that it is the same render.
