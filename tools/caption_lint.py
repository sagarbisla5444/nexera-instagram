"""Caption gate for NEXERA posts. Run BEFORE asking the owner for approval and again before publishing.
Usage: python3 -I tools/caption_lint.py posts/<slug>/caption.txt [--story]
  --story = the caption belongs to the fictional Nexera Story Files series (needs the 'fictional story' line).
Exit code 0 = PASS, 1 = FAIL. Fix every FAIL line; WARN lines are judgement calls."""
import sys, re
path = sys.argv[1]; story = '--story' in sys.argv
t = open(path, encoding='utf-8').read().strip()
lines = [l for l in t.splitlines() if l.strip()]
fails, warns = [], []
DISC = 'General information only, not advice for your specific case.'
if DISC.lower() not in t.lower(): fails.append(f'missing disclaimer line: "{DISC}"')
if (story or re.search(r'\bepisode\b|ramesh|storyfiles', t, re.I)) and 'a fictional story' not in t.lower():
    fails.append('story-series caption must say "A fictional story." (above the disclaimer)')
# hashtags: the last line(s) must be real #tags, nothing else mixed in
tag_lines = [l for l in lines if l.lstrip().startswith('#')]
if not tag_lines: fails.append('no hashtag line')
else:
    toks = ' '.join(tag_lines).split()
    bad = [x for x in toks if not x.startswith('#')]
    if bad: fails.append(f'hashtag line has words without # ({" ".join(bad[:5])}...): every token must be #Tag, no spaces inside a tag')
    tags = [x.lower() for x in toks if x.startswith('#')]
    if len(tags) != len(set(tags)): fails.append('duplicate hashtags')
    if not 3 <= len(tags) <= 5: fails.append(f'{len(tags)} hashtags; Instagram allows 5 per post, use 3 to 5')
    if '#nexerafinancial' not in tags: warns.append('#NEXERAFinancial missing (brand tag; keep it within the 5-tag limit)')
    if '#rohtak' not in tags or '#haldwani' not in tags: warns.append('local tags #Rohtak #Haldwani missing')
    if lines[-1] is not tag_lines[-1] and not lines[-1].lstrip().startswith('#'): fails.append('hashtags must be the last line')
body = t
if len(lines[0]) > 125: warns.append(f'hook line is {len(lines[0])} chars (aim under 125)')
if re.search('[—–]', t): fails.append('em/en dash found (looks machine-written); use a comma or full stop')
# ICAI advertising guardrails: no solicitation, no superlatives, no prices/offers
SOLICIT = [r'karwana hai', r'madad chahiye', r'help chahiye', r'contact us', r'call us', r'dm us', r'dm for', r'free consultation',
           r'\bbest\b', r'no\.?\s?1', r'number one', r'guarantee', r'100%', r'\boffer\b', r'discount', r'testimonial', r'hire us', r'sampark', r'humse']
for p in SOLICIT:
    m = re.search(p, t, re.I)
    if m: fails.append(f'ICAI risk phrase "{m.group(0)}": informative only, no solicitation, offers, prices or superlatives')
if re.search(r'penalt|jurmana|jail|saza', t, re.I): warns.append('penalty/legal consequence mentioned: needs two sources on file for the exact amount')
if re.search(r'comment mein gst likho', t, re.I): warns.append('"comment GST" prompt kept as an engagement prompt only; it must not promise help, service or advice')
for l in fails: print('FAIL', l)
for l in warns: print('WARN', l)
print('PASS' if not fails else 'FAILED', f'({len(fails)} fail, {len(warns)} warn)')
sys.exit(1 if fails else 0)
