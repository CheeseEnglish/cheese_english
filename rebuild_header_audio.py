#!/usr/bin/env python3
"""Rebuild header audio-bar data-say: intro + section 1 + section 3 + summary only."""
import re, glob

def clean_html(s):
    s = re.sub(r'<br\s*/?>', ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = s.replace('&#x27;', "'").replace('&#39;', "'").replace('&apos;', "'")
    s = s.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    return s.strip()

def encode_attr(s):
    return s.replace('"', '&quot;')

files = sorted(glob.glob('day-*.html'))
modified = 0

for fname in files:
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()

    # Only process regular lessons (have section 1 heading AND audio-bar)
    if not re.search(r'<h2 class="h">1\.', content):
        continue
    hm = re.search(r'(<div class="audio-bar" data-say=")([^"]*?)(")', content)
    if not hm:
        continue

    original = content

    # === 1. Extract DAY number and title ===
    day_m = re.search(r'<div class="nh-tag">DAY<b>(\d+)</b>', content)
    day_num = day_m.group(1) if day_m else '0'

    title_m = re.search(r'<h1[^>]*>(.*?)</h1>', content)
    title = clean_html(title_m.group(1)) if title_m else ''

    # === 2. Extract cheese intro dialogue ===
    intro_m = re.search(r'cheese-intro.*?data-say="([^"]*)"', content)
    intro_say = intro_m.group(1).replace('&#x27;', "'").replace('&#39;', "'").replace('&apos;', "'").replace('&quot;', '"') if intro_m else ''

    # === 3. Extract section 1 text (from spk buttons) ===
    sec1_start = re.search(r'<h2 class="h">1\.', content)
    sec2_start = re.search(r'<h2 class="h">2\.', content)
    if sec1_start and sec2_start:
        sec1_region = content[sec1_start.end():sec2_start.start()]
        sec1_says = re.findall(r'data-say="([^"]*)"', sec1_region)
        sec1_text = ' '.join(
            s.replace('&#x27;', "'").replace('&#39;', "'").replace('&apos;', "'").replace('&quot;', '"')
            for s in sec1_says
        )
    else:
        sec1_text = ''

    # === 4. Extract section 3 title and text ===
    sec3_heading_m = re.search(r'<h2 class="h">3\.\s*([^<]+?)(?:<button|</h2>)', content)
    sec3_title = sec3_heading_m.group(1).strip() if sec3_heading_m else ''

    sec3_spk_m = re.search(r'<h2 class="h">3\.[^<]*<button class="spk"[^>]*data-say="([^"]*)"', content)
    sec3_text = sec3_spk_m.group(1).replace('&#x27;', "'").replace('&#39;', "'").replace('&apos;', "'").replace('&quot;', '"') if sec3_spk_m else ''

    # If no section 3 spk button, extract from card texts
    if not sec3_text:
        cards = re.findall(r'<div style="font-size:18px;text-align:center">(.*?)</div>', content)
        if cards:
            sec3_text = ' '.join(clean_html(c) for c in cards)

    # === 5. Extract Today's Summary text ===
    summary_m = re.search(r'Today.s Summary[^<]*<button class="spk hspk"[^>]*data-say="([^"]*)"', content)
    summary_text = summary_m.group(1).replace('&#x27;', "'").replace('&#39;', "'").replace('&apos;', "'").replace('&quot;', '"') if summary_m else ''

    # === Build new header data-say ===
    parts = []

    # Day intro
    parts.append(f"Day {day_num}. {title}")

    # Cheese dialogue
    if intro_say:
        parts.append(intro_say)

    # Section 1
    if sec1_text:
        parts.append(f"Number one. {sec1_text}")

    # Section 3
    if sec3_text:
        sec3_title_part = f"{sec3_title}. " if sec3_title else ''
        parts.append(f"Number three. {sec3_title_part}{sec3_text}")

    # Today's Summary
    if summary_text:
        parts.append(f"Today's summary. {summary_text}")

    new_say = encode_attr(' '.join(parts))

    # Replace in content
    old_say = hm.group(2)
    if old_say != new_say:
        content = content[:hm.start(2)] + new_say + content[hm.end(2):]
        modified += 1

        with open(fname, 'w', encoding='utf-8') as f:
            f.write(content)

print(f'Header audio-bar rebuilt: {modified} files')
