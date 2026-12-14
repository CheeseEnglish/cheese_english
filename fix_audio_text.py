#!/usr/bin/env python3
"""Fix section 3 spk button and header audio-bar section 3 text to match actual card content."""
import re, glob, html

def strip_html(s):
    """Remove HTML tags and decode entities."""
    s = re.sub(r'<[^>]+>', '', s)
    s = s.replace('&#x27;', "'").replace('&#39;', "'").replace('&apos;', "'")
    s = s.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    return s.strip()

def encode_for_attr(s):
    """Encode text for use in HTML attribute (data-say)."""
    # Keep apostrophes as-is for TTS, but escape quotes
    return s.replace('"', '&quot;')

files = sorted(glob.glob('day-*.html'))
sec3_spk_fixed = 0
header_fixed = 0
total_files_modified = 0

for fname in files:
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content

    # === Extract section 3 card texts (the GROUND TRUTH) ===
    # Cards are in <div style="font-size:18px;text-align:center">...</div>
    cards = re.findall(r'<div style="font-size:18px;text-align:center">(.*?)</div>', content)
    if not cards:
        continue

    cards_clean = [strip_html(c) for c in cards]
    cards_text = ' '.join(cards_clean)

    # For data-say attribute, encode properly
    cards_say = encode_for_attr(cards_text)

    # === Fix 1: Section 3 heading spk button ===
    # Pattern: <h2 class="h">3. TITLE<button class="spk" ... data-say="OLD" aria-label="Listen: OLD">
    sec3_spk_pattern = re.compile(
        r'(<h2 class="h">3\.[^<]*<button class="spk"[^>]*?)data-say="([^"]*)"([^>]*?)aria-label="([^"]*)"'
    )

    m = sec3_spk_pattern.search(content)
    if m:
        old_say = m.group(2)
        # Normalize for comparison
        old_norm = old_say.replace('&#x27;', "'").replace('&#39;', "'").replace('&apos;', "'")
        cards_norm = cards_text

        if old_norm != cards_norm:
            new_aria = encode_for_attr(f"Listen: {cards_text}")
            replacement = f'{m.group(1)}data-say="{cards_say}"{m.group(3)}aria-label="{new_aria}"'
            content = content[:m.start()] + replacement + content[m.end():]
            sec3_spk_fixed += 1

    # === Fix 2: Header audio-bar section 3 portion ===
    # Find the header audio-bar data-say
    header_pattern = re.compile(r'(<div class="audio-bar" data-say=")([^"]*?)(")')
    hm = header_pattern.search(content)

    if hm:
        header_say = hm.group(2)

        # Find "Number three." in header and extract section 3 title from heading
        if 'Number three.' in header_say:
            # Get section 3 title from HTML heading
            title_match = re.search(r'<h2 class="h">3\.\s*([^<]+?)(?:<button|</h2>)', content)
            sec3_title = title_match.group(1).strip() if title_match else ''

            # Split header at "Number three."
            before_sec3, after_sec3 = header_say.split('Number three.', 1)

            # Find the end of section 3 in header (next boundary)
            end_markers = ['Activity one.', 'Activity 1.', "Today's summary.", "Today&#39;s summary."]
            end_pos = len(after_sec3)
            end_marker_used = ''
            for marker in end_markers:
                idx = after_sec3.find(marker)
                if idx != -1 and idx < end_pos:
                    end_pos = idx
                    end_marker_used = marker

            rest_after_sec3 = after_sec3[end_pos:]

            # Build new section 3 text
            # Encode section 3 title for attribute
            sec3_title_encoded = encode_for_attr(sec3_title)
            if sec3_title_encoded and not sec3_title_encoded.endswith('.') and not sec3_title_encoded.endswith('!') and not sec3_title_encoded.endswith('?'):
                sec3_title_encoded += '.'

            new_sec3 = f' {sec3_title_encoded} {cards_say}' if sec3_title_encoded else f' {cards_say}'

            new_header = before_sec3 + 'Number three.' + new_sec3 + ' ' + rest_after_sec3

            # Normalize for comparison
            old_norm2 = after_sec3[:end_pos].replace('&#x27;', "'").replace('&#39;', "'")
            new_norm2 = new_sec3.replace('&#x27;', "'").replace('&#39;', "'")

            if old_norm2.strip() != new_norm2.strip():
                content = content[:hm.start(2)] + new_header + content[hm.end(2):]
                header_fixed += 1

    if content != original:
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(content)
        total_files_modified += 1

print(f'Section 3 spk button fixed: {sec3_spk_fixed}')
print(f'Header audio-bar section 3 fixed: {header_fixed}')
print(f'Total files modified: {total_files_modified}')
