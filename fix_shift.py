#!/usr/bin/env python3
"""Fix off-by-one shift in reading-029 through reading-042.
   Also fix reading-001 title: Little Goat → Young Goat."""
import re, html as htmlmod

def make_page(num, title, story_html, moral_html, vocab_rows, tts_text):
    prev_link = f"reading-{num-1:03d}.html"
    next_link = f"reading-{num+1:03d}.html"
    tts_escaped = htmlmod.escape(tts_text, quote=True)
    title_escaped = htmlmod.escape(title, quote=True)

    vocab_html = ""
    for en, kr in vocab_rows:
        vocab_html += f'<tr><td class="en">{en}</td><td class="kr">{kr}</td></tr>\n'

    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light only">
<title>Reading {num} – {title}</title>
<style>
:root{{color-scheme:light only}}html{{background:#e9e4d6}}
body{{margin:0;background:#e9e4d6;font-family:'Fredoka','Noto Sans KR',sans-serif}}
.sheet{{width:794px;max-width:100%;margin:0 auto}}
.pg{{box-sizing:border-box;padding:32px 40px 72px;background:#FFF8E7;color:#2B2D42;font-size:18px;line-height:1.7;display:flex;flex-direction:column;gap:20px;position:relative;min-height:100vh}}
.rh{{display:flex;align-items:center;gap:16px;margin:0}}
.rh-tag{{flex:none;background:#27AE60;color:#fff;font-weight:700;font-size:16px;letter-spacing:1px;border-radius:14px;padding:10px 16px;text-align:center;line-height:1.1}}
.rh-tag b{{display:block;font-size:28px;letter-spacing:0}}
.rh-t{{min-width:0;flex:1}}
.rh-t h1{{margin:0;font-size:32px;line-height:1.2;font-weight:700;color:#3B2A20}}
.rh-t .rsub{{margin:4px 0 0;font-size:15px;color:#7A6656}}
.story-img{{text-align:center;margin:0}}
.story-img img{{width:100%;max-width:480px;border-radius:18px;border:4px solid #6B4E37;display:block;margin:0 auto}}
.story-box{{background:#fff;border:4px solid #6B4E37;border-radius:22px;padding:24px 28px;font-size:19px;line-height:1.8;color:#2B2D42}}
.story-box p{{margin:0 0 14px}}
.story-box p:last-child{{margin:0}}
.moral{{background:#FFF4C7;border:3px dashed #E8952B;border-radius:16px;padding:14px 20px;font-size:18px;font-weight:600;color:#C2410C;text-align:center}}
.vocab-title{{font-size:24px;font-weight:700;color:#C2410C;margin:0}}
.vocab-table{{width:100%;border-collapse:collapse;background:#fff;border:4px solid #6B4E37;border-radius:22px;overflow:hidden}}
.vocab-table th{{background:#F2A93B;color:#fff;font-size:16px;font-weight:600;padding:10px 16px;text-align:left}}
.vocab-table td{{padding:10px 16px;border-top:2px solid #F0E6D6;font-size:17px;vertical-align:top}}
.vocab-table tr:hover td{{background:#FFF8E7}}
.vocab-table .en{{font-weight:600;color:#2B2D42}}
.vocab-table .kr{{color:#7A6656}}
.audio-bar{{display:flex;align-items:center;gap:5px;background:transparent;border-radius:10px;padding:3px 8px 3px 5px;flex:none}}
.audio-bar .ab-play{{width:24px;height:24px;border-radius:50%;background:#27AE60;border:none;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;flex:none}}
.audio-bar .ab-play svg{{width:11px;height:11px}}
.audio-bar .ab-track{{flex:1;min-width:40px;width:40px;max-width:40px;height:3px;background:#E0CBAE;border-radius:2px;position:relative}}
.audio-bar .ab-track-fill{{height:100%;width:0%;background:#27AE60;border-radius:2px}}
.audio-bar .ab-time{{font-family:'Fredoka',sans-serif;font-size:10px;color:#9B8570;white-space:nowrap}}
.pfoot{{position:absolute;left:0;right:0;bottom:0;height:40px;background:#e9e4d6;color:#3B2A20;display:flex;align-items:center;justify-content:center;gap:12px;padding:0 40px;font-family:Fredoka,"Noto Sans KR",sans-serif;font-size:13px;font-weight:500}}
@media(max-width:520px){{
  .pg{{padding:20px 16px 72px}}
  .rh-t h1{{font-size:24px}}
  .story-box{{padding:16px 18px;font-size:17px}}
  .vocab-table td,.vocab-table th{{padding:8px 12px;font-size:15px}}
}}
@media print{{.dnav{{display:none!important}}.pfoot{{display:none}}}}
</style>
</head><body>

<style>.dnav .logo img{{width:28px;height:28px;border-radius:50%;object-fit:cover}}
@media print{{.dnav{{display:none!important}}}}</style>
<nav class="dnav" style="padding:8px 16px;display:flex;justify-content:space-between;align-items:center;z-index:30;font-family:'Fredoka','Noto Sans KR',sans-serif;font-size:13px;box-sizing:border-box;min-width:100%" aria-label="Reading navigation">
<a class="bk" href="{prev_link}" style="box-sizing:border-box;height:36px;padding:0 18px;display:inline-flex;align-items:center;justify-content:center;gap:4px;font-family:'Fredoka','Noto Sans KR',sans-serif;font-size:13px;font-weight:600;color:#6B4E37;background:linear-gradient(180deg,#FFF8EE 0%,#F5EBDA 100%);border:2px solid #E8D5B0;border-radius:18px;text-decoration:none;line-height:1;white-space:nowrap">&#9664; Back</a>
<a class="logo" href="index.html#reading" target="_top" style="flex:1;height:36px;display:inline-flex;align-items:center;justify-content:center;gap:6px;font-weight:700;color:#27AE60;font-size:16px;text-decoration:none;padding:0;background:none;border:none"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#27AE60" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>Reading</a>
<a class="nx" href="{next_link}" style="box-sizing:border-box;height:36px;padding:0 18px;display:inline-flex;align-items:center;justify-content:center;gap:4px;font-family:'Fredoka','Noto Sans KR',sans-serif;font-size:13px;font-weight:600;color:#6B4E37;background:linear-gradient(180deg,#FFF8EE 0%,#F5EBDA 100%);border:2px solid #E8D5B0;border-radius:18px;text-decoration:none;line-height:1;white-space:nowrap">Next &#9654;</a>
</nav>

<div class="sheet">
<div class="pg">
<div class="pfoot"><span>&#169; Cheese English. All rights reserved.</span></div>

<header class="rh">
<div class="rh-tag">READING<b>{num}</b></div>
<div class="rh-t">
<h1>{title}</h1>
<div class="rsub" style="display:flex;align-items:center;gap:8px">Aesop&#39;s Fables<span style="flex:1"></span>
<div class="audio-bar" data-say="{tts_escaped}"><button class="ab-play" onclick="abPlay(this)" aria-label="Play"><svg viewBox="0 0 12 12"><path d="M3 1.5v9l7.5-4.5z" fill="#fff"/></svg></button><div class="ab-track"><div class="ab-track-fill"></div></div><span class="ab-time">0:00</span></div>
</div>
</div>
</header>

<div class="story-img"><img src="reading_img/reading-{num:03d}.png" alt="{title_escaped}" onerror="this.parentElement.style.display='none'"></div>

<div class="story-box">
{story_html}
</div>

<div class="moral">{moral_html}</div>

<h2 class="vocab-title">Words &amp; Phrases</h2>
<table class="vocab-table">
<thead><tr><th>English</th><th>Korean</th></tr></thead>
<tbody>
{vocab_html}
</tbody>
</table>

</div>
</div>

<script>
function abPlay(btn){{
  var bar=btn.closest('.audio-bar');
  var text=bar.dataset.say;
  if(!text)return;
  if(window.speechSynthesis.speaking){{window.speechSynthesis.cancel();btn.innerHTML='<svg viewBox="0 0 12 12"><path d="M3 1.5v9l7.5-4.5z" fill="#fff"/></svg>';return}}
  var u=new SpeechSynthesisUtterance(text);u.lang='en-US';u.rate=0.85;
  btn.innerHTML='<svg viewBox="0 0 12 12"><rect x="2" y="2" width="3" height="8" rx="1" fill="#fff"/><rect x="7" y="2" width="3" height="8" rx="1" fill="#fff"/></svg>';
  u.onend=function(){{btn.innerHTML='<svg viewBox="0 0 12 12"><path d="M3 1.5v9l7.5-4.5z" fill="#fff"/></svg>'}};
  window.speechSynthesis.speak(u);
}}
(function(){{
  var sx,sy;
  document.addEventListener('touchstart',function(e){{var t=e.changedTouches[0];sx=t.pageX;sy=t.pageY}},{{passive:true}});
  document.addEventListener('touchend',function(e){{
    var t=e.changedTouches[0],dx=t.pageX-sx,dy=t.pageY-sy;
    if(Math.abs(dx)<60||Math.abs(dy)>Math.abs(dx)*0.5)return;
    var links=document.querySelectorAll('.dnav a');
    for(var i=0;i<links.length;i++){{
      if(dx<0&&/Next/.test(links[i].textContent)){{links[i].click();return}}
      if(dx>0&&/Back/.test(links[i].textContent)){{links[i].click();return}}
    }}
  }},{{passive:true}});
}})();
</script>'''

# ─── Extract existing content from files 029-041 ───
existing = {}
for n in range(29, 42):
    fname = f"reading-{n:03d}.html"
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()

    m = re.search(r'<h1>([^<]+)</h1>', content)
    title = m.group(1).strip()

    m = re.search(r'<div class="story-box">\s*(.*?)\s*</div>\s*<div class="moral">', content, re.DOTALL)
    story = m.group(1).strip()

    m = re.search(r'<div class="moral">(.*?)</div>', content, re.DOTALL)
    moral = m.group(1).strip()

    vocab = re.findall(r'<td class="en">([^<]*)</td><td class="kr">([^<]*)</td>', content)

    m = re.search(r'data-say="([^"]+)"', content)
    tts = htmlmod.unescape(m.group(1).strip()) if m else ''

    existing[n] = {'title': title, 'story': story, 'moral': moral, 'vocab': vocab, 'tts': tts}

# ─── New story for #29: The Rat and the Elephant ───
story_29 = {
    'title': "The Rat and the Elephant",
    'story': """<p>A <b>Rat</b> was traveling along the King's highway. He was a very <b>proud</b> Rat, considering his small size and the bad <b>reputation</b> all Rats have.</p>

<p>As Mr. Rat walked along, he noticed a great <b>commotion</b> up the road, and soon a grand <b>procession</b> came in view. It was the King and his followers.</p>

<p>The King rode on a huge <b>Elephant</b> covered with the most beautiful <b>decorations</b>. With the King were the royal Dog and Cat. A great <b>crowd</b> of people followed the procession. They were so taken up with <b>admiration</b> of the Elephant, that the Rat was not noticed. His pride was <b>hurt</b>.</p>

<p>"What <b>fools</b>!" he cried. "Look at me, and you will soon forget that <b>clumsy</b> Elephant! Is it his great size that makes your eyes pop out? Why, I have eyes and ears and as many legs as he! I am of just as much <b>importance</b>, and—"</p>

<p>But just then the royal Cat <b>spotted</b> him, and the next instant, the Rat knew he was <b>not</b> quite so important as an Elephant.</p>""",
    'moral': "A <b>resemblance</b> to the great in some things does not make us <b>great</b>.",
    'vocab': [("proud", "자만하는"), ("reputation", "평판"), ("procession", "행렬"), ("elephant", "코끼리"), ("admiration", "감탄"), ("clumsy", "덩치 큰, 둔한"), ("importance", "중요성"), ("resemblance", "닮음")],
    'tts': "The Rat and the Elephant. A Rat was traveling along the King's highway. He was a very proud Rat, considering his small size and the bad reputation all Rats have. As Mr. Rat walked along, he noticed a great commotion up the road, and soon a grand procession came in view. It was the King and his followers. The King rode on a huge Elephant covered with the most beautiful decorations. With the King were the royal Dog and Cat. A great crowd of people followed the procession. They were so taken up with admiration of the Elephant, that the Rat was not noticed. His pride was hurt. What fools! he cried. Look at me, and you will soon forget that clumsy Elephant! Is it his great size that makes your eyes pop out? Why, I have eyes and ears and as many legs as he! I am of just as much importance, and. But just then the royal Cat spotted him, and the next instant, the Rat knew he was not quite so important as an Elephant. A resemblance to the great in some things does not make us great."
}

# ─── Write corrected files ───
# File 029 = new story (Rat and Elephant)
page = make_page(29, story_29['title'], story_29['story'], story_29['moral'], story_29['vocab'], story_29['tts'])
with open("reading-029.html", 'w', encoding='utf-8') as f:
    f.write(page)
print("✅ reading-029.html → The Rat and the Elephant (NEW)")

# Files 030-042: shift content from existing[29]-existing[41]
for target_num in range(30, 43):
    source_num = target_num - 1  # content currently in file N-1
    src = existing[source_num]
    page = make_page(target_num, src['title'], src['story'], src['moral'], src['vocab'], src['tts'])
    with open(f"reading-{target_num:03d}.html", 'w', encoding='utf-8') as f:
        f.write(page)
    print(f"✅ reading-{target_num:03d}.html → {src['title']} (was in {source_num:03d})")

# ─── Fix reading-001: Little Goat → Young Goat ───
with open("reading-001.html", 'r', encoding='utf-8') as f:
    c1 = f.read()
c1_new = c1.replace("Little Goat", "Young Goat").replace("little goat", "young goat")
if c1_new != c1:
    with open("reading-001.html", 'w', encoding='utf-8') as f:
        f.write(c1_new)
    print("✅ reading-001.html → Fixed 'Little Goat' → 'Young Goat'")

print("\nDone! Fixed 15 files total.")
