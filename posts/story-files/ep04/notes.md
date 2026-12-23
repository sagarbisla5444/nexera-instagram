# Ep04 audit and fix (23 Dec 2026, owner asked to audit past reels and fix the gaps)
Stats pulled 23 Dec (Windsor, last 30 days):
| Reel | Views | Skip | Avg watch | Shares |
|---|---|---|---|---|
| Story Files 01 (₹ figure hook) | 161 | 47.9% | 11.2s | 0 |
| Story Files 02 | 287 | 61.1% | 8.8s | 4 |
| Story Files 03 (posted from app, comment CTA, no disclaimer) | 138 | 62.0% | 7.5s | 0 |
| Text reels (advance tax, GSTR-9, refund, belated) | 35-139 | 69-80% | 3.0-5.1s | 0 |
Reading: story format still beats text reels (skip 48-62% vs 69-80%). Ep02 is the best on reach and the only one with shares. The rupee-figure hook (ep01) has the lowest skip. Saves are almost zero on every reel; comments are zero, so the "comment GST" CTA on ep03 brought nothing.
Gaps found in ep04 (made with ep02-08 on 17 Dec, same flaws as ep01-03): subtitles at y 1530-1720 (Instagram's caption and buttons cover them below y 1440); hook text starts at y 138 (top UI zone); end card has no disclaimer; caption had 7 hashtags (limit 5).
Fixed in reel_v2.mp4 (audio untouched): whole frame scaled to 72% and placed at x151,y170 on a blurred copy of itself, so every line of text now sits between y 246 and y 1420; end card now says "A fictional story. General information only, not advice for your specific case."; caption cut to 5 hashtags and says it is fictional.
Not fixable without the Sarvam key (re-voicing): the spoken and on-screen closing line "Comment mein GST likho" (not on the playbook's CTA list; owner's call); hook has no rupee figure.

## reel_v3.mp4 (23 Dec, after the owner gave the Sarvam key) = version to post
- New hook voice (Aditya): "सिर्फ 64 रुपये का bill... और customer वापस दुकान पर!" On screen: "₹64 KA BILL / GALAT GST RATE / GRAHAK WAPAS KYUN?" (₹64 is the total printed on the bill in the shot). The old 4-line hook subtitle is gone, and the hook shot is a closer crop of the bill.
- Closing line "Comment mein GST likho" replaced with the allowed CTA: "Save करो, और दुकान पर bill बनाने वाले को share करो।" / "Save karo, aur bill banane wale ko share karo."
- Middle 4-25 s and end card unchanged apart from the v2 safe-zone fix and disclaimer. Under the new lines, a loop of the reel's own background bed.
- Caption line 1 now has the ₹64 figure.
Published 23 Dec 12:31 IST via Windsor after the owner's YES: media 17903692377394326, https://www.instagram.com/reel/DhSCv_9SxQv/ . Comment 17920001352559412 posted (owner to pin in the app).
