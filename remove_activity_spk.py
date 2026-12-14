#!/usr/bin/env python3
"""Remove speaker/listen buttons from Activity 1 and Activity 2 sections only."""
import re, glob, os

spk_btn_pattern = re.compile(
    r'<button class="spk"[^>]*onclick="say\(this\)"[^>]*>'
    r'<svg[^>]*>.*?</svg></button>'
)

# Activity 2 heading hspk button pattern
hspk_btn_pattern = re.compile(
    r'<button class="spk hspk"[^>]*onclick="say\(this\)"[^>]*>'
    r'<svg[^>]*>.*?</svg></button>'
)

files = sorted(glob.glob('day-*.html'))
modified = 0
total_removed = 0

for f in files:
    with open(f, 'r', encoding='utf-8') as fh:
        content = fh.read()

    if 'Activity 1' not in content:
        continue

    original = content
    removed_count = 0

    # Find the Activity 1 start and Activity 3 / Today's Summary start
    act1_match = re.search(r'Activity 1\.', content)
    if not act1_match:
        continue

    act1_start = act1_match.start()

    # Find Activity 3 or Today's Summary (whichever comes first after Activity 2)
    act3_match = re.search(r'Activity 3\.', content[act1_start:])
    summary_match = re.search(r"Today&#39;s Summary|Today's Summary|Today&apos;s Summary", content[act1_start:])

    if act3_match:
        end_pos = act1_start + act3_match.start()
    elif summary_match:
        end_pos = act1_start + summary_match.start()
    else:
        # Fallback: use a large region after Activity 1
        end_pos = len(content)

    # Split content into 3 parts: before Activity 1, Activity 1+2 region, after
    before = content[:act1_start]
    region = content[act1_start:end_pos]
    after = content[end_pos:]

    # Remove all spk buttons in the Activity 1+2 region
    new_region, n1 = spk_btn_pattern.subn('', region)
    removed_count += n1

    new_region, n2 = hspk_btn_pattern.subn('', new_region)
    removed_count += n2

    # Clean up Activity 2 heading: remove flex styling if button was removed
    # Pattern: <h2 class="h" style="display:flex;align-items:center;gap:12px">Activity 2.
    # Should become: <h2 class="h">Activity 2.
    new_region = re.sub(
        r'<h2 class="h" style="display:flex;align-items:center;gap:12px">(Activity 2\.)',
        r'<h2 class="h">\1',
        new_region
    )

    content = before + new_region + after

    if content != original:
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(content)
        modified += 1
        total_removed += removed_count
        print(f'{f}: removed {removed_count} buttons')

print(f'\nDone: {modified} files modified, {total_removed} buttons removed total')
