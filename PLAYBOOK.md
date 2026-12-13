# NEXERA Instagram – daily reel routine

Account: **nexerafinancialservices** (Windsor connector `instagram`, account id `17841476010732394`).
Media hosting: this repo, served from `https://raw.githubusercontent.com/sagarbisla5444/nexera-instagram/main/<path>`.
Tools: `tools/make_reel.py` (renders a reel from a JSON spec, `--preview` makes a contact sheet), `tools/make_music.py` (original royalty-free music bed).

## Hard rules (never break)
1. **Approval before every post.** Prepare the reel, send it to the owner, and publish ONLY after an explicit "yes" for that specific reel in this session. A yes from an earlier day never counts. No reply = do not post.
2. **CA / ICAI compliance** (a practising CA is involved): informative content only. No fees or prices, no offers or discounts, no "best / No.1 / guaranteed", no client testimonials, no comparison with other firms, no "DM us for service" pitch. Allowed CTA: "Save this", "Share with someone who…", "Follow for weekly tax updates".
3. **Facts:** every date, section number, limit or rate must be confirmed by at least two reliable sources found today (prefer incometax.gov.in, gst.gov.in, cbic-gst.gov.in, mca.gov.in, PIB, then major outlets like Economic Times, Business Standard, Taxmann, CAclubindia). If sources disagree, leave the detail out. End every reel and caption with: "General information only, not advice for your specific case."
4. Language: **English**. Brand: navy #0F1E3D, gold #C9A54C, cream #F7F4EC, NEXERA footer (built into the template).
5. No ads, boosts or anything that spends money without the owner's separate approval of the exact budget.

## Daily steps
1. **Learn from past reels.** With `get_data` on connector `instagram` (date_preset `last_30dT`), pull for each reel: `media_id, timestamp, media_caption, media_views, media_reach, media_reel_avg_watch_time, media_reel_skip_rate, media_saved, media_shares, media_reel_total_interactions`. Append new rows to `data/performance.csv`. Note which hook style had the lowest skip rate and highest avg watch time; prefer that style.
2. **Find today's trend.** Use WebSearch (several searches) for: tax / GST / MCA / RBI / personal-finance news in India from the last 48 hours; due dates in the next 14 days; what finance reels in India are trending this week (formats, hook phrasing, topics people are asking about). Pick ONE topic that is timely, useful to salaried people or small businesses in Haryana / Uttarakhand, and explainable in 25 seconds.
3. **Write and score hooks.** Draft 3 hook lines (title of scene 1, max ~8 words). Score each 1–5 on: stops the scroll in 1.5 s, specific (date / number / consequence), loss-aversion or curiosity, matches what is trending, readable on a phone. Pick the highest. Strong patterns: "Missed X? Do this before <date>", "3 mistakes that get your ITR notice", "Your <thing> changes from <date>", a question the viewer answers "yes" to. Write the scores and the reason into `posts/<date>-<slug>/notes.md`.
4. **Build the reel.** Write `posts/<date>-<slug>/spec.json`: 4–6 scenes, 20–35 s total, scene 1 = hook (3.5–4.5 s, optionally 3 `pills`), middle scenes one idea each (`kicker`, `title`, `tag`, `card` with **bold**), last scene = takeaway + save/share line + `small` disclaimer. Make music: `python3 tools/make_music.py posts/<…>/music.m4a <total seconds> <day-of-year>` and set `"music"` in the spec. Render: `python3 tools/make_reel.py posts/<…>/spec.json posts/<…>/reel.mp4 --preview posts/<…>/preview.jpg`. Look at the preview; fix any text that overflows or wraps badly and render again.
5. **Caption** (`caption.txt`): line 1 = hook (under 125 characters), then 3–5 short value lines, then the save/share CTA, the disclaimer line, then 8–12 hashtags mixing broad (#IncomeTax #GST), specific (#ITR #GSTR3B …) and local (#Rohtak #Haldwani #Haryana #Uttarakhand), plus #NEXERAFinancial.
6. **Commit and push** the post folder (`git -c push.negotiate=true push`).
7. **Ask for approval.** Send `reel.mp4` with SendUserFile, then SendUserMessage with the caption, the hook you chose and why, the sources used, and the planned publish time. Also send a PushNotification. Ask: "Reply YES to publish at <time>, or tell me what to change."
8. **On YES:** if it is earlier than the publish time, schedule a send_later message in this session for the publish time and publish then; otherwise publish immediately. Publish with `execute_action` → `create_video_post` (`video_url` = raw GitHub URL of reel.mp4, `caption`, `thumb_offset` 500, `share_to_feed` true). Fetch the permalink, append a row to `data/posts.csv` (date, time, slug, hook, media_id, permalink) and reply with the link.
9. If changes are requested, edit, re-render, and ask again. If there is no YES by 22:00 IST, do not post; say it was skipped.

## Publish time
Default **18:30 IST** (Mon–Fri) and **12:30 IST** (Sat–Sun). After 15 reels, compare views and reach by posting hour in `data/performance.csv` and move to the best-performing hour; write the change and reason here.
