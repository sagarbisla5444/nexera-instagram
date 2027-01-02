# Spot 3 mistakes on this GST bill (built 2 Jan 2027, owner's request)

Status: **draft, not approved, not published.** `preview_novoice.mp4` has music only (SARVAM_API_KEY is missing, and the playbook says no reel without voice). Final: add the key, then `python3 tools/make_reel.py posts/2027-01-02-spot-3-bill-mistakes/spec.json posts/2027-01-02-spot-3-bill-mistakes/reel.mp4 --preview posts/2027-01-02-spot-3-bill-mistakes/preview.jpg`. Or the owner records the voice lines below himself (face or voice) and we mux them.

## Competitor research (public sources only; Instagram blocks reading reels directly)
- CA Mukander Beniwal (210K, avg 21.1K views): top 10 = 72.4K, 52.8K, 51.7K, 31.7K, 28.1K, 26.8K, 24.3K, 20.7K, 16.3K, 14.7K. Three of them drew 258, 385 and 157 comments against 0-7 on the others, which points to a comment prompt ("comment X") doing the work. Topics are not listed (Reelax).
- Finance with Shreem, top 5 = 3.06M views: 1.19M interview-question hook ("the cost of not knowing"), 935K step-by-step equation, 653K "as per your demand", 185K shock case + Part 2, 99K "Day 44" numbering (the weakest). Reels run 68-100 s. Bilingual hooks, building on-screen text, comment CTA (Scrptly).
- ICICI Bank (regulated brand), top 4 = 35.5M: 18.4M "CAN YOU SPOT IT?" scam puzzle, 7.2M relatable problem, 6.3M Hindi story with a person, 3.5M plain feature announcement (the lowest). 24-45 s (Scrptly).
- CA Sarthak Ahuja 3.9M (ER 0.33-1.7%), CA Nidhi Nagori 1.4M (ER 2.16%), CA Rachana Ranade 1.2M, CA Jay Desai 400K (taxation), CA Twinkle Jain 418K (Confluencr, Qoruz, HypeAuditor). Per-reel numbers are behind paywalls.
- Local Rohtak/Haldwani firms: only websites and directory listings found (Disytax, TaxClue, IndiaMART). No active Instagram reels found, so the local space on Instagram is open.

## What works, and what this reel takes from it
| Pattern (who) | In this reel |
|---|---|
| Challenge/puzzle hook "Can you spot it?" (ICICI 18.4M, top) | "Spot 3 mistakes" + a real-looking bill + a 5-second countdown, all on frame 0 |
| Cost of not knowing (Shreem 1.19M) | Each mistake ends with what it costs: ITC at risk, wrong tax head, missing HSN |
| Comment prompt drives comments (Beniwal 258/385) | "Comment the number: 1, 2 or 3" (an answer, not a solicitation) |
| Relatable local person (ICICI 6.3M; our ep04 48% skip) | Rohtak to Rohtak kirana bill |
| Step-by-step build (Shreem 935K) | Bill rows circled one by one, then the fixed bill |
| Better than them | 29 s instead of 68-100 s (our data: average watch time is 5-6 s, so shorter wins); picture changes every 5 s; Hinglish voice; local |

## Facts (two sources each)
1. Recipient name, address and GSTIN are required on the invoice when the recipient is registered (Rule 46, CBIC; ClearTax). Without the GSTIN, the supplier reports the bill as B2C, it does not reach the buyer's GSTR-2B, and ITC can be denied (GSTAT Agra, Vijay Pal Singh vs Bostik, TaxGuru 16 Dec 2026; s.16(2)(aa)).
2. Same-state sale: CGST + SGST. IGST paid by mistake has to be paid again under the correct head, and the wrong head refunded under s.77 CGST / s.19 IGST (Circular 162/18/2021; Busy).
3. HSN: 4 digits on B2B invoices up to Rs 5 crore turnover, 6 digits above (from 1 Apr 2021; ClearTax; Rule 46 proviso, CBIC).

## Voice lines (Hinglish, one per scene)
1. इस GST bill में 3 गलतियाँ हैं। 5 second में ढूंढो।
2. पहली गलती: buyer का GSTIN नहीं। ये bill आपके GSTR-2B में नहीं दिखेगा।
3. दूसरी गलती: Rohtak से Rohtak sale, पर IGST लगा दिया। Same state में CGST और SGST लगता है।
4. तीसरी गलती: HSN code नहीं। 5 crore तक turnover पर B2B bill में 4-digit HSN ज़रूरी है।
5. सही bill ऐसा दिखता है: buyer GSTIN, HSN code, और CGST plus SGST।
6. आपने कितनी गलतियाँ पकड़ीं? Comment में number लिखो, और ये reel किसी दुकानदार को भेजो।

Caption: `caption.txt` (lint PASS, 0 warn). Pinned comment idea: "Answer: 3. Aapne kitni pakdi thi?"

## Sources
- https://getreelax.com/instagram/ca.mukanderbeniwal/
- https://scrptly.io/learn/finance-with-shreem-instagram-reels
- https://scrptly.io/learn/icici-bank-instagram-reels
- https://confluencr.com/top-8-chartered-accountants-on-instagram/
- https://qoruz.com/casarthakahuja/instagram
- https://influencers.hypeauditor.com/instagram/casarthakahuja/
- https://taxinformation.cbic.gov.in/content/html/tax_repository/gst/rules/cgst_rules/active/chapter6/rule46_v1.00.html
- https://cleartax.in/s/gst-invoice-details
- https://taxguru.in/goods-and-service-tax/gst-itc-denied-invoices-without-recipient-gstin-buyer-debit-notes-gstat-agra.html
- https://gstcouncil.gov.in/sites/default/files/2024-06/circular_20no._20162_18_2021_gst.pdf
- https://busy.in/gst/wrong-gst-type-charged-a-gst-invoice-mistake-correction-checklist/
