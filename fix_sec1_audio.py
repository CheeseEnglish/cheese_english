#!/usr/bin/env python3
"""Fix section 1 spk button data-say to match actual visible card text."""
import re, glob

def clean_text(raw):
    """Convert HTML text to plain text for data-say."""
    s = re.sub(r'<br\s*/?>', ' ', raw)
    s = re.sub(r'<[^>]+>', '', s)
    s = s.replace('&#x27;', "'").replace('&#39;', "'").replace('&apos;', "'")
    s = s.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    return s.strip()

def encode_attr(s):
    """Encode for HTML attribute."""
    return s.replace('"', '&quot;')

files = sorted(glob.glob('day-*.html'))
total_fixed = 0
total_files = 0

for fname in files:
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content

    sec1_m = re.search(r'<h2 class="h">1\.', content)
    sec2_m = re.search(r'<h2 class="h">2\.', content)
    if not sec1_m or not sec2_m:
        continue

    sec1_start = sec1_m.end()
    sec1_end = sec2_m.start()
    sec1 = content[sec1_start:sec1_end]

    # Find all spk buttons with data-say in section 1
    # Pattern: <button class="spk" onclick="say(this)" data-say="..." aria-label="...">
    spk_pattern = re.compile(
        r'(<button class="spk"[^>]*?)data-say="([^"]*)"([^>]*?)aria-label="([^"]*)"'
    )

    # Find all visible text divs in section 1 (26px or 24px font-size)
    text_pattern = re.compile(r'<div style="font-size:2[0-9]px;[^"]*">(.*?)</div>')

    texts_raw = text_pattern.findall(sec1)
    spk_matches = list(spk_pattern.finditer(sec1))

    if len(texts_raw) != len(spk_matches):
        continue

    new_sec1 = sec1
    offset = 0
    fixes_in_file = 0

    for text_raw, spk_m in zip(texts_raw, spk_matches):
        clean = clean_text(text_raw)
        old_say = spk_m.group(2).replace('&#x27;', "'").replace('&#39;', "'").replace('&apos;', "'")

        if old_say != clean:
            new_say = encode_attr(clean)
            new_aria = encode_attr(f"Listen: {clean}")

            old_full = spk_m.group(0)
            new_full = f'{spk_m.group(1)}data-say="{new_say}"{spk_m.group(3)}aria-label="{new_aria}"'

            # Replace in section 1
            pos = new_sec1.find(old_full, offset)
            if pos >= 0:
                new_sec1 = new_sec1[:pos] + new_full + new_sec1[pos+len(old_full):]
                offset = pos + len(new_full)
                fixes_in_file += 1

    if fixes_in_file > 0:
        content = content[:sec1_start] + new_sec1 + content[sec1_end:]
        total_fixed += fixes_in_file
        total_files += 1

    # === Also fix header audio-bar section 1 portion ===
    header_pattern = re.compile(r'(<div class="audio-bar" data-say=")([^"]*?)(")')
    hm = header_pattern.search(content)

    if hm and 'Number one.' in hm.group(2):
        header_say = hm.group(2)

        # Get updated section 1 text (combined from card texts)
        sec1_updated = content[sec1_start:sec1_end]
        updated_texts = text_pattern.findall(sec1_updated)
        sec1_combined = ' '.join(clean_text(t) for t in updated_texts)
        sec1_combined_encoded = encode_attr(sec1_combined)

        # Extract current section 1 from header
        after1 = header_say.split('Number one.')[1]
        before1 = header_say.split('Number one.')[0] + 'Number one.'

        # Find end of section 1 in header
        for d in ['Number two.', 'Number three.', 'Activity one.']:
            idx = after1.find(d)
            if idx >= 0:
                old_sec1_header = after1[:idx].strip()
                rest = after1[idx:]
                break
        else:
            old_sec1_header = after1.strip()
            rest = ''

        old_norm = old_sec1_header.replace('&#x27;', "'").replace('&#39;', "'").replace('&apos;', "'")
        new_norm = sec1_combined

        if old_norm != new_norm:
            new_header = before1 + ' ' + sec1_combined_encoded + ' ' + rest
            content = content[:hm.start(2)] + new_header + content[hm.end(2):]

    if content != original:
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(content)
        if fixes_in_file == 0:
            total_files += 1

print(f'Section 1 spk buttons fixed: {total_fixed} in {total_files} files')
