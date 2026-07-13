# Platform publishing playbook

## Shared preflight

Before any upload:

1. Confirm the local file is the current ChatCut render and passes `scripts/check_video.py`.
2. Confirm the visible account name. If the user named an expected account, require an exact match.
3. Search existing works or notes using the exact title or a distinctive phrase.
4. Reuse the approved topic and claims from the video. Do not invent performance claims, prices, guarantees, customer data, or contact details.
5. Publish only the platforms named by the user.

If the user did not name an account, use the single clearly visible logged-in account only when the current request explicitly authorized publishing. If multiple accounts or profiles are plausible, stop before submission and ask which one to use.

## Douyin

- Prefer a concise conflict or consequence title, normally within 30 characters.
- Use a short description that states the problem, the method, and the intended audience.
- Add 4-6 relevant hashtags; avoid unrelated trending tags.
- Default after explicit publish authorization: public and immediate publishing.
- Disable simultaneous Toutiao publishing unless the user explicitly requests it.
- Do not enable products, location, group sharing, paid promotion, or campaign association unless requested.
- After submission, verify the exact work card in works management. Record `已发布`, `审核中`, or the precise failure state.

## Xiaohongshu

- Keep the title short and result-led, normally within 20 Chinese characters.
- Make the body scannable with short paragraphs, numbered signals, and action steps.
- Use 5-6 relevant hashtags such as topic, industry, customer acquisition, operations, or sales.
- Default after explicit publish authorization: public and immediate publishing.
- Do not add products, location, groups, events, collections, chapters, or commercial declarations unless requested or required.
- Treat a `/publish/success` page as authoritative submission success. When practical, also check note management for the exact title and review state.

## Browser recovery and handoff

- Follow the current Chrome control skill exactly.
- If an existing tab cannot be claimed, use a fresh tab in the same logged-in profile before asking the user to repeat work.
- If login is required, preserve the page as a handoff and ask the user to sign in.
- If a CAPTCHA appears, ask the user to handle it.
- Finalize browser tabs only after verification; keep the final success or management page as the deliverable.

## Result record

For each platform, retain:

- Account display name.
- Final title.
- Visibility and timing.
- Success or review state.
- Verification surface used.
