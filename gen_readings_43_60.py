#!/usr/bin/env python3
"""Generate reading-043.html through reading-060.html
   File numbers match TOC row numbers exactly."""
import html

def make_page(num, title, story_html, moral_html, vocab_rows, tts_text):
    prev_link = f"reading-{num-1:03d}.html"
    next_link = f"reading-{num+1:03d}.html"
    tts_escaped = html.escape(tts_text, quote=True)
    title_escaped = html.escape(title, quote=True)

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

# ─── Stories 43–60 (file number = TOC row number) ───

stories = [
    # 43 - The Birds, the Beasts, and the Bat
    (43, "The Birds, the Beasts, and the Bat",
     """<p>The <b>Birds</b> and the <b>Beasts</b> declared <b>war</b> against each other. It was a terrible <b>battle</b>. Many animals died on both sides.</p>

<p>Now the <b>Bat</b> family had not joined either side. When they saw the Birds <b>winning</b>, they said they were Birds. But when the Beasts started winning, they <b>immediately</b> said they were Beasts.</p>

<p>When the battle was over, everyone <b>discussed</b> the Bat's behavior. Such <b>deceit</b> could not be forgiven. Both Birds and Beasts agreed to <b>drive out</b> the Bats.</p>

<p>And since then, the Bat family <b>hides</b> in dark towers and old ruins, flying out only at <b>night</b>.</p>""",
     "The <b>deceitful</b> have no <b>friends</b>.",
     [("bird", "새"), ("beast", "짐승"), ("war", "전쟁"), ("battle", "전투"), ("bat", "박쥐"), ("deceit", "속임수"), ("drive out", "쫓아내다"), ("immediately", "즉시")],
     "The Birds, the Beasts, and the Bat. The Birds and the Beasts declared war against each other. It was a terrible battle. Many animals died on both sides. Now the Bat family had not joined either side. When they saw the Birds winning, they said they were Birds. But when the Beasts started winning, they immediately said they were Beasts. When the battle was over, everyone discussed the Bat's behavior. Such deceit could not be forgiven. Both Birds and Beasts agreed to drive out the Bats. And since then, the Bat family hides in dark towers and old ruins, flying out only at night. The deceitful have no friends."),

    # 44 - The Lion, the Bear, and the Fox
    (44, "The Lion, the Bear, and the Fox",
     """<p>Just as a great <b>Bear</b> rushed to catch a young goat, a <b>Lion</b> jumped from another direction at the same <b>prey</b>. The two fought hard for the prize until they had both received so many <b>wounds</b> that they fell down, unable to continue the <b>battle</b>.</p>

<p>Just then a <b>Fox</b> ran up. He grabbed the young goat and ran away as fast as he could, while the Lion and the Bear watched in <b>helpless</b> anger.</p>

<p>"How much better it would have been," they said, "to have <b>shared</b> in a friendly way."</p>""",
     "Those who do all the <b>work</b> do not always get the <b>reward</b>.",
     [("prey", "먹잇감"), ("wound", "상처"), ("battle", "전투"), ("helpless", "무력한"), ("share", "나누다"), ("grab", "움켜잡다"), ("rush", "돌진하다"), ("reward", "보상")],
     "The Lion, the Bear, and the Fox. Just as a great Bear rushed to catch a young goat, a Lion jumped from another direction at the same prey. The two fought hard for the prize until they had both received so many wounds that they fell down, unable to continue the battle. Just then a Fox ran up. He grabbed the young goat and ran away as fast as he could, while the Lion and the Bear watched in helpless anger. How much better it would have been, they said, to have shared in a friendly way. Those who do all the work do not always get the reward."),

    # 45 - The Wolf and the Lamb
    (45, "The Wolf and the Lamb",
     """<p>A young <b>Lamb</b> stood drinking one morning by a <b>stream</b>. That same morning a hungry <b>Wolf</b> came by farther up the stream, looking for something to eat. He soon saw the Lamb.</p>

<p>"How <b>dare</b> you make my water dirty!" he shouted <b>fiercely</b>. "You deserve to be <b>punished</b>!"</p>

<p>"But sir," replied the <b>trembling</b> Lamb, "please do not be angry! I cannot make your water dirty. You are <b>upstream</b> and I am downstream."</p>

<p>"You <b>do</b> make it dirty!" said the Wolf. "And I heard that you said bad things about me last year!"</p>

<p>"How could I?" said the Lamb. "I was not <b>born</b> until this year."</p>

<p>"If it was not you, it was your brother!"</p>

<p>"I have no brothers."</p>

<p>"Well then," said the Wolf, "it was someone in your <b>family</b>. But I will not be talked out of my breakfast." And the Wolf took the poor Lamb away.</p>""",
     "The <b>bully</b> can always find an <b>excuse</b>.",
     [("lamb", "어린 양"), ("stream", "시냇물"), ("dare", "감히 ~하다"), ("fiercely", "사납게"), ("punish", "벌을 주다"), ("tremble", "떨다"), ("upstream", "상류에"), ("excuse", "변명")],
     "The Wolf and the Lamb. A young Lamb stood drinking one morning by a stream. That same morning a hungry Wolf came by farther up the stream, looking for something to eat. He soon saw the Lamb. How dare you make my water dirty! he shouted fiercely. You deserve to be punished! But sir, replied the trembling Lamb, please do not be angry! I cannot make your water dirty. You are upstream and I am downstream. You do make it dirty! said the Wolf. And I heard that you said bad things about me last year! How could I? said the Lamb. I was not born until this year. If it was not you, it was your brother! I have no brothers. Well then, said the Wolf, it was someone in your family. But I will not be talked out of my breakfast. And the Wolf took the poor Lamb away. The bully can always find an excuse."),

    # 46 - The Wolf and the Sheep
    (46, "The Wolf and the Sheep",
     """<p>A <b>Wolf</b> had been hurt in a fight with a Bear. He could not <b>move</b> and could not get food or water. A <b>Sheep</b> passed by near his hiding place, and the Wolf called to him.</p>

<p>"Please <b>fetch</b> me a drink of water," he begged. "That might give me enough <b>strength</b> so I can get some real food."</p>

<p>"Real food!" said the Sheep. "That means <b>me</b>, I suppose. If I bring you a drink, it would only help wash me down your <b>throat</b>. Do not talk to me about a drink!"</p>""",
     "A <b>trick</b> is easily <b>seen through</b>.",
     [("fetch", "가져오다"), ("strength", "힘"), ("throat", "목구멍"), ("beg", "간청하다"), ("suppose", "짐작하다"), ("trick", "속임수"), ("seen through", "간파되다"), ("hiding place", "은신처")],
     "The Wolf and the Sheep. A Wolf had been hurt in a fight with a Bear. He could not move and could not get food or water. A Sheep passed by near his hiding place, and the Wolf called to him. Please fetch me a drink of water, he begged. That might give me enough strength so I can get some real food. Real food! said the Sheep. That means me, I suppose. If I bring you a drink, it would only help wash me down your throat. Do not talk to me about a drink! A trick is easily seen through."),

    # 47 - The Rabbits and the Frogs
    (47, "The Rabbits and the Frogs",
     """<p><b>Rabbits</b>, as you know, are very <b>timid</b>. The smallest shadow sends them running in <b>fright</b> to a hiding place. Once they decided to die rather than live in such <b>misery</b>.</p>

<p>But while they were talking about how to meet death, they heard a <b>noise</b> and quickly ran toward a <b>pond</b>. On the way they passed a family of <b>Frogs</b> sitting on the bank. In an <b>instant</b> the frightened Frogs jumped into the mud for safety.</p>

<p>"Look," cried a Rabbit, "things are not so bad after all! Here are <b>creatures</b> who are even afraid of <b>us</b>!"</p>""",
     "However <b>unfortunate</b> we may be, there is always someone <b>worse off</b>.",
     [("timid", "겁이 많은"), ("fright", "공포"), ("misery", "비참함"), ("pond", "연못"), ("instant", "순간"), ("creature", "생물"), ("unfortunate", "불행한"), ("worse off", "더 나쁜 처지인")],
     "The Rabbits and the Frogs. Rabbits, as you know, are very timid. The smallest shadow sends them running in fright to a hiding place. Once they decided to die rather than live in such misery. But while they were talking about how to meet death, they heard a noise and quickly ran toward a pond. On the way they passed a family of Frogs sitting on the bank. In an instant the frightened Frogs jumped into the mud for safety. Look, cried a Rabbit, things are not so bad after all! Here are creatures who are even afraid of us! However unfortunate we may be, there is always someone worse off."),

    # 48 - The Fox and the Stork
    (48, "The Fox and the Stork",
     """<p>The <b>Fox</b> one day thought of a plan to <b>amuse</b> himself at the cost of the <b>Stork</b>. "You must come and eat dinner with me today," he said, smiling at the <b>trick</b> he was going to play.</p>

<p>For dinner the Fox served <b>soup</b>. But it was set out in a very <b>shallow</b> dish. All the Stork could do was wet the very tip of his <b>bill</b>. Not a drop of soup could he get. But the Fox lapped it up easily.</p>

<p>The hungry Stork was <b>displeased</b> at the trick. But he stayed calm. Not long after, he <b>invited</b> the Fox to dinner. The Fox arrived on time, and the Stork served a fish dinner that smelled very good. But it was served in a tall <b>jar</b> with a very narrow <b>neck</b>. The Stork could easily eat with his long bill, but all the Fox could do was lick the outside of the jar.</p>""",
     "Do not play <b>tricks</b> on others unless you can take the same <b>treatment</b>.",
     [("amuse", "즐겁게 하다"), ("shallow", "얕은"), ("bill", "부리"), ("displeased", "불쾌한"), ("invite", "초대하다"), ("jar", "항아리"), ("narrow", "좁은"), ("treatment", "대우")],
     "The Fox and the Stork. The Fox one day thought of a plan to amuse himself at the cost of the Stork. You must come and eat dinner with me today, he said, smiling at the trick he was going to play. For dinner the Fox served soup. But it was set out in a very shallow dish. All the Stork could do was wet the very tip of his bill. Not a drop of soup could he get. But the Fox lapped it up easily. The hungry Stork was displeased at the trick. But he stayed calm. Not long after, he invited the Fox to dinner. The Fox arrived on time, and the Stork served a fish dinner that smelled very good. But it was served in a tall jar with a very narrow neck. The Stork could easily eat with his long bill, but all the Fox could do was lick the outside of the jar. Do not play tricks on others unless you can take the same treatment."),

    # 49 - The Travelers and the Sea
    (49, "The Travelers and the Sea",
     """<p>Two <b>Travelers</b> were walking along the <b>seashore</b>. Far out they saw something riding on the <b>waves</b>.</p>

<p>"Look," said one, "a great <b>ship</b> from distant lands, carrying rich <b>treasures</b>!"</p>

<p>The object came <b>nearer</b> to the shore.</p>

<p>"No," said the other, "that is not a treasure ship. That is a small <b>fishing</b> boat."</p>

<p>Still nearer came the object. The waves <b>washed</b> it up on shore.</p>

<p>"It is a <b>chest</b> of gold lost from some shipwreck," they cried. Both Travelers rushed to the beach, but there they found nothing but a <b>water-soaked</b> log.</p>""",
     "Do not let your <b>hopes</b> carry you away from <b>reality</b>.",
     [("traveler", "나그네"), ("seashore", "해안"), ("wave", "파도"), ("treasure", "보물"), ("nearer", "더 가까이"), ("chest", "상자"), ("water-soaked", "물에 젖은"), ("reality", "현실")],
     "The Travelers and the Sea. Two Travelers were walking along the seashore. Far out they saw something riding on the waves. Look, said one, a great ship from distant lands, carrying rich treasures! The object came nearer to the shore. No, said the other, that is not a treasure ship. That is a small fishing boat. Still nearer came the object. The waves washed it up on shore. It is a chest of gold lost from some shipwreck, they cried. Both Travelers rushed to the beach, but there they found nothing but a water-soaked log. Do not let your hopes carry you away from reality."),

    # 50 - The Wolf and the Lion
    (50, "The Wolf and the Lion",
     """<p>A <b>Wolf</b> had stolen a <b>Lamb</b> and was carrying it off to eat. But his plans changed very much when he met a <b>Lion</b>, who took the Lamb away from him without any <b>excuse</b>.</p>

<p>The Wolf went to a safe <b>distance</b> and then said in a hurt voice:</p>

<p>"You have no <b>right</b> to take my <b>property</b> like that!"</p>

<p>The Lion looked back and said:</p>

<p>"Your property? Did you <b>buy</b> it, or did the <b>Shepherd</b> give it to you? Tell me, how did you <b>get</b> it?"</p>""",
     "What is <b>stolen</b> can easily be <b>lost</b>.",
     [("steal", "훔치다"), ("excuse", "변명"), ("distance", "거리"), ("right", "권리"), ("property", "재산, 소유물"), ("shepherd", "양치기"), ("stolen", "훔친"), ("lost", "잃은")],
     "The Wolf and the Lion. A Wolf had stolen a Lamb and was carrying it off to eat. But his plans changed very much when he met a Lion, who took the Lamb away from him without any excuse. The Wolf went to a safe distance and then said in a hurt voice: You have no right to take my property like that! The Lion looked back and said: Your property? Did you buy it, or did the Shepherd give it to you? Tell me, how did you get it? What is stolen can easily be lost."),

    # 51 - The Deer and His Reflection
    (51, "The Deer and His Reflection",
     """<p>A <b>Deer</b>, drinking from a clear <b>spring</b>, saw himself in the water. He greatly <b>admired</b> the beautiful shape of his <b>antlers</b>, but he was very <b>ashamed</b> of his thin legs.</p>

<p>"How can it be," he sighed, "that I have such ugly <b>legs</b> when I have such a <b>magnificent</b> crown?"</p>

<p>At that moment he smelled a <b>panther</b> and in an instant was running away through the <b>forest</b>. But as he ran, his wide antlers caught in the <b>branches</b> of the trees, and soon the Panther caught up with him. Then the Deer realized that the legs he was so ashamed of would have <b>saved</b> him, if not for his beautiful but <b>useless</b> antlers.</p>""",
     "We often value the <b>beautiful</b> and ignore the <b>useful</b>.",
     [("spring", "샘"), ("admire", "감탄하다"), ("antler", "뿔 (사슴)"), ("ashamed", "부끄러운"), ("magnificent", "웅장한"), ("branch", "나뭇가지"), ("useless", "쓸모없는"), ("realize", "깨닫다")],
     "The Deer and His Reflection. A Deer, drinking from a clear spring, saw himself in the water. He greatly admired the beautiful shape of his antlers, but he was very ashamed of his thin legs. How can it be, he sighed, that I have such ugly legs when I have such a magnificent crown? At that moment he smelled a panther and in an instant was running away through the forest. But as he ran, his wide antlers caught in the branches of the trees, and soon the Panther caught up with him. Then the Deer realized that the legs he was so ashamed of would have saved him, if not for his beautiful but useless antlers. We often value the beautiful and ignore the useful."),

    # 52 - The Peacock
    (52, "The Peacock",
     """<p>The <b>Peacock</b>, they say, did not at first have his beautiful <b>feathers</b>. The goddess Juno, whose <b>favorite</b> he was, gave them to him when he begged for a <b>train</b> of feathers to stand out from the other birds.</p>

<p>Then, dressed in his <b>finery</b>, gleaming with green, gold, purple, and blue, he walked <b>proudly</b> among the birds. All looked at him with <b>envy</b>.</p>

<p>But then the Peacock saw an <b>Eagle</b> flying high up in the blue sky and wanted to fly too. He lifted his <b>wings</b> and tried to rise from the ground. But the <b>weight</b> of his beautiful feathers held him down. Instead of flying up to greet the morning sun, he had to walk the ground like any common bird.</p>""",
     "Do not give up your <b>freedom</b> for the sake of <b>show</b>.",
     [("feather", "깃털"), ("favorite", "가장 좋아하는"), ("finery", "화려한 장식"), ("proudly", "자랑스럽게"), ("envy", "부러움"), ("eagle", "독수리"), ("weight", "무게"), ("freedom", "자유")],
     "The Peacock. The Peacock, they say, did not at first have his beautiful feathers. The goddess Juno, whose favorite he was, gave them to him when he begged for a train of feathers to stand out from the other birds. Then, dressed in his finery, gleaming with green, gold, purple, and blue, he walked proudly among the birds. All looked at him with envy. But then the Peacock saw an Eagle flying high up in the blue sky and wanted to fly too. He lifted his wings and tried to rise from the ground. But the weight of his beautiful feathers held him down. Instead of flying up to greet the morning sun, he had to walk the ground like any common bird. Do not give up your freedom for the sake of show."),

    # 53 - The Mice and the Weasels
    (53, "The Mice and the Weasels",
     """<p>The <b>Weasels</b> and the <b>Mice</b> were always fighting. In every battle the Weasels won and ate many of the Mice. So the Mice called a meeting and decided that their army needed <b>leaders</b>. They chose the best Mice to be <b>generals</b>.</p>

<p>To stand out from the <b>soldiers</b>, the new leaders tied tall <b>decorations</b> of feathers and straw on their heads. Then after long <b>preparation</b>, they sent a challenge to the Weasels.</p>

<p>The Weasels attacked in large numbers. Soon the Mouse army <b>ran away</b>. The common soldiers easily slipped into their <b>holes</b>, but the Mouse leaders could not <b>squeeze</b> through the narrow openings because of their tall head decorations. Not one of them <b>escaped</b>.</p>""",
     "<b>Greatness</b> has its <b>penalties</b>.",
     [("weasel", "족제비"), ("leader", "지도자"), ("general", "장군"), ("soldier", "군인"), ("decoration", "장식"), ("preparation", "준비"), ("squeeze", "비집고 들어가다"), ("escape", "탈출하다")],
     "The Mice and the Weasels. The Weasels and the Mice were always fighting. In every battle the Weasels won and ate many of the Mice. So the Mice called a meeting and decided that their army needed leaders. They chose the best Mice to be generals. To stand out from the soldiers, the new leaders tied tall decorations of feathers and straw on their heads. Then after long preparation, they sent a challenge to the Weasels. The Weasels attacked in large numbers. Soon the Mouse army ran away. The common soldiers easily slipped into their holes, but the Mouse leaders could not squeeze through the narrow openings because of their tall head decorations. Not one of them escaped. Greatness has its penalties."),

    # 54 - The Wolf and the Lean Dog
    (54, "The Wolf and the Lean Dog",
     """<p>A Wolf near a <b>village</b> one evening met a Dog. It was a very <b>lean</b> and bony Dog. The Wolf would have turned away from such a poor <b>meal</b>, but he was very hungry. So he moved toward the Dog.</p>

<p>"Let me tell you something," said the Dog. "Look at my <b>ribs</b>. I am nothing but skin and bone. But in a few days my master will give a big <b>feast</b>. I will grow fine and <b>fat</b> on the food from the table. <b>Then</b> is the time to eat me."</p>

<p>The Wolf thought this was a good idea and went away, <b>promising</b> to return.</p>

<p>Some days later the Wolf came back. He found the Dog in his master's <b>yard</b> and asked him to come out.</p>

<p>"Sir," said the Dog with a <b>grin</b>, "I would love to come out. I will be there as soon as the <b>guard</b> opens the door."</p>

<p>But the "guard" was a <b>huge</b> Dog. So the Wolf decided not to wait and ran away.</p>""",
     "Do not <b>trust</b> the promises of those who want to <b>trick</b> you.",
     [("lean", "마른"), ("rib", "갈비뼈"), ("feast", "잔치"), ("fat", "살찐"), ("promise", "약속하다"), ("yard", "마당"), ("grin", "씩 웃다"), ("guard", "경비원")],
     "The Wolf and the Lean Dog. A Wolf near a village one evening met a Dog. It was a very lean and bony Dog. The Wolf would have turned away from such a poor meal, but he was very hungry. So he moved toward the Dog. Let me tell you something, said the Dog. Look at my ribs. I am nothing but skin and bone. But in a few days my master will give a big feast. I will grow fine and fat on the food from the table. Then is the time to eat me. The Wolf thought this was a good idea and went away, promising to return. Some days later the Wolf came back. He found the Dog in his master's yard and asked him to come out. Sir, said the Dog with a grin, I would love to come out. I will be there as soon as the guard opens the door. But the guard was a huge Dog. So the Wolf decided not to wait and ran away. Do not trust the promises of those who want to trick you."),

    # 55 - The Fox and the Lion
    (55, "The Fox and the Lion",
     """<p>A very young <b>Fox</b>, who had never before seen a <b>Lion</b>, happened to meet one in the forest. A single look was enough to send the Fox running at top <b>speed</b> for the nearest hiding place.</p>

<p>The <b>second</b> time the Fox saw the Lion, he stopped behind a tree to look at him for a moment before <b>sneaking</b> away.</p>

<p>But the <b>third</b> time, the Fox went <b>boldly</b> up to the Lion and said, "Hello there, old friend."</p>""",
     "Getting <b>used to</b> something makes it less <b>scary</b>.",
     [("speed", "속도"), ("second", "두 번째의"), ("sneak", "몰래 가다"), ("third", "세 번째의"), ("boldly", "대담하게"), ("used to", "~에 익숙한"), ("scary", "무서운"), ("happen to", "우연히 ~하다")],
     "The Fox and the Lion. A very young Fox, who had never before seen a Lion, happened to meet one in the forest. A single look was enough to send the Fox running at top speed for the nearest hiding place. The second time the Fox saw the Lion, he stopped behind a tree to look at him for a moment before sneaking away. But the third time, the Fox went boldly up to the Lion and said, Hello there, old friend. Getting used to something makes it less scary."),

    # 56 - The Lion and the Donkey
    (56, "The Lion and the Donkey",
     """<p>A <b>Lion</b> and a <b>Donkey</b> agreed to go <b>hunting</b> together. They saw some Wild Goats run into a <b>cave</b> and made a plan to catch them. The Donkey was to go into the cave and <b>drive</b> the Goats out, while the Lion would stand at the entrance to <b>catch</b> them.</p>

<p>The plan worked <b>perfectly</b>. The Donkey made such a terrible noise in the cave, <b>kicking</b> and braying with all his might, that the Goats came running out in <b>panic</b>, only to be caught by the Lion.</p>

<p>The Donkey came proudly out of the cave.</p>

<p>"Did you see how I made them <b>run</b>?" he said.</p>

<p>"Yes, indeed," answered the Lion, "and if I had not known you, I would <b>certainly</b> have run, too."</p>""",
     "The loud <b>boaster</b> does not <b>impress</b> those who know him.",
     [("hunting", "사냥"), ("cave", "동굴"), ("drive out", "몰아내다"), ("perfectly", "완벽하게"), ("kicking", "발로 차며"), ("panic", "공포"), ("certainly", "확실히"), ("boaster", "허풍쟁이")],
     "The Lion and the Donkey. A Lion and a Donkey agreed to go hunting together. They saw some Wild Goats run into a cave and made a plan to catch them. The Donkey was to go into the cave and drive the Goats out, while the Lion would stand at the entrance to catch them. The plan worked perfectly. The Donkey made such a terrible noise in the cave, kicking and braying with all his might, that the Goats came running out in panic, only to be caught by the Lion. The Donkey came proudly out of the cave. Did you see how I made them run? he said. Yes, indeed, answered the Lion, and if I had not known you, I would certainly have run, too. The loud boaster does not impress those who know him."),

    # 57 - The Dog and His Master's Dinner
    (57, "The Dog and His Master's Dinner",
     """<p>A Dog had learned to carry his master's <b>dinner</b> to him every day. He was very <b>faithful</b> to his job, though the smell of the good food in the <b>basket</b> tempted him.</p>

<p>The Dogs in the <b>neighborhood</b> noticed the basket and found out what was in it. They tried many times to <b>steal</b> it from him. But he always <b>guarded</b> it well.</p>

<p>Then one day all the Dogs in the neighborhood got together and <b>blocked</b> his way. The Dog tried to run away from them. But at last he stopped to <b>argue</b>.</p>

<p>That was his <b>mistake</b>. They soon made him feel so foolish that he dropped the basket and grabbed a large piece of meat for himself.</p>

<p>"Very well," he said, "you <b>divide</b> the rest."</p>""",
     "Do not stop to <b>argue</b> with <b>temptation</b>.",
     [("faithful", "충실한"), ("basket", "바구니"), ("neighborhood", "이웃, 동네"), ("steal", "훔치다"), ("guard", "지키다"), ("argue", "말다툼하다"), ("mistake", "실수"), ("temptation", "유혹")],
     "The Dog and His Master's Dinner. A Dog had learned to carry his master's dinner to him every day. He was very faithful to his job, though the smell of the good food in the basket tempted him. The Dogs in the neighborhood noticed the basket and found out what was in it. They tried many times to steal it from him. But he always guarded it well. Then one day all the Dogs in the neighborhood got together and blocked his way. The Dog tried to run away from them. But at last he stopped to argue. That was his mistake. They soon made him feel so foolish that he dropped the basket and grabbed a large piece of meat for himself. Very well, he said, you divide the rest. Do not stop to argue with temptation."),

    # 58 - The Vain Jackdaw and his Borrowed Feathers
    (58, "The Vain Jackdaw and his Borrowed Feathers",
     """<p>A <b>Jackdaw</b> flew over the garden of the King's palace. There he saw a flock of royal <b>Peacocks</b> in all their beautiful <b>feathers</b>.</p>

<p>Now the black Jackdaw was not a very <b>handsome</b> bird. Yet he thought that all he needed was a dress like theirs. So he picked up some <b>dropped</b> feathers of the Peacocks and stuck them among his own black feathers.</p>

<p>Dressed in his <b>borrowed</b> feathers, he walked proudly among the birds. Then he flew down into the garden among the Peacocks. But they soon saw who he was. <b>Angry</b> at the trick, they pulled away the borrowed feathers and also some of his own.</p>

<p>The poor Jackdaw returned <b>sadly</b> to his old friends. But they had not forgotten his <b>proud</b> behavior toward them, and they drove him away.</p>""",
     "<b>Borrowed</b> feathers do not make <b>fine</b> birds.",
     [("jackdaw", "갈까마귀"), ("peacock", "공작새"), ("handsome", "잘생긴"), ("borrowed", "빌린"), ("angry", "화난"), ("proud", "거만한"), ("sadly", "슬프게"), ("vain", "허영심 많은")],
     "The Vain Jackdaw and his Borrowed Feathers. A Jackdaw flew over the garden of the King's palace. There he saw a flock of royal Peacocks in all their beautiful feathers. Now the black Jackdaw was not a very handsome bird. Yet he thought that all he needed was a dress like theirs. So he picked up some dropped feathers of the Peacocks and stuck them among his own black feathers. Dressed in his borrowed feathers, he walked proudly among the birds. Then he flew down into the garden among the Peacocks. But they soon saw who he was. Angry at the trick, they pulled away the borrowed feathers and also some of his own. The poor Jackdaw returned sadly to his old friends. But they had not forgotten his proud behavior toward them, and they drove him away. Borrowed feathers do not make fine birds."),

    # 59 - The Monkey and the Dolphin
    (59, "The Monkey and the Dolphin",
     """<p>A Greek <b>ship</b> heading for Athens was <b>wrecked</b> near the coast. <b>Dolphins</b>, who were very friendly toward people, carried the survivors on their backs to <b>shore</b>.</p>

<p>One of the Dolphins saw a <b>Monkey</b> struggling in the water. Thinking it was a man, he let the Monkey climb onto his back and <b>swam</b> toward shore.</p>

<p>"You are a <b>citizen</b> of Athens, are you not?" asked the Dolphin.</p>

<p>"Yes," answered the Monkey <b>proudly</b>. "My family is one of the greatest in the city."</p>

<p>"Then of course you often visit <b>Piraeus</b>," said the Dolphin.</p>

<p>"Yes, yes," replied the Monkey. "He is my very best <b>friend</b>."</p>

<p>This answer surprised the Dolphin, because Piraeus is a <b>place</b>, not a person. He turned his head and saw what he was really carrying. Without another word, he <b>dived</b> and left the foolish Monkey to take care of himself.</p>""",
     "One <b>lie</b> leads to <b>another</b>.",
     [("wreck", "난파시키다"), ("dolphin", "돌고래"), ("shore", "해안"), ("citizen", "시민"), ("proudly", "자랑스럽게"), ("reply", "대답하다"), ("dive", "잠수하다"), ("lie", "거짓말")],
     "The Monkey and the Dolphin. A Greek ship heading for Athens was wrecked near the coast. Dolphins, who were very friendly toward people, carried the survivors on their backs to shore. One of the Dolphins saw a Monkey struggling in the water. Thinking it was a man, he let the Monkey climb onto his back and swam toward shore. You are a citizen of Athens, are you not? asked the Dolphin. Yes, answered the Monkey proudly. My family is one of the greatest in the city. Then of course you often visit Piraeus, said the Dolphin. Yes, yes, replied the Monkey. He is my very best friend. This answer surprised the Dolphin, because Piraeus is a place, not a person. He turned his head and saw what he was really carrying. Without another word, he dived and left the foolish Monkey to take care of himself. One lie leads to another."),

    # 60 - The Wolf and the Donkey
    (60, "The Wolf and the Donkey",
     """<p>A <b>Donkey</b> was eating grass in a field near a <b>wood</b> when he saw a <b>Wolf</b> hiding in the shadows. He easily guessed what the Wolf wanted and thought of a plan to <b>save</b> himself. So he <b>pretended</b> he was hurt and began to walk with difficulty.</p>

<p>When the Wolf came up, he asked the Donkey what had made him <b>limp</b>, and the Donkey replied that he had stepped on a sharp <b>thorn</b>.</p>

<p>"Please <b>pull</b> it out," he said, groaning as if in pain. "If you do not, it might <b>stick</b> in your throat when you eat me."</p>

<p>The Wolf saw the <b>wisdom</b> of this advice. So the Donkey lifted up his foot and the Wolf began to search for the thorn.</p>

<p>Just then the Donkey <b>kicked</b> out with all his might, sending the Wolf flying. And while the Wolf was getting slowly to his feet, the Donkey <b>galloped</b> away to safety.</p>

<p>"I deserved it," growled the Wolf. "I am a <b>hunter</b>, not a doctor."</p>""",
     "Stick to what you <b>know</b> best.",
     [("pretend", "~인 척하다"), ("limp", "절뚝거리다"), ("thorn", "가시"), ("pull out", "빼내다"), ("wisdom", "지혜"), ("kick", "차다"), ("gallop", "질주하다"), ("deserve", "~을 받을 만하다")],
     "The Wolf and the Donkey. A Donkey was eating grass in a field near a wood when he saw a Wolf hiding in the shadows. He easily guessed what the Wolf wanted and thought of a plan to save himself. So he pretended he was hurt and began to walk with difficulty. When the Wolf came up, he asked the Donkey what had made him limp, and the Donkey replied that he had stepped on a sharp thorn. Please pull it out, he said, groaning as if in pain. If you do not, it might stick in your throat when you eat me. The Wolf saw the wisdom of this advice. So the Donkey lifted up his foot and the Wolf began to search for the thorn. Just then the Donkey kicked out with all his might, sending the Wolf flying. And while the Wolf was getting slowly to his feet, the Donkey galloped away to safety. I deserved it, growled the Wolf. I am a hunter, not a doctor. Stick to what you know best."),
]

# Generate all files
for num, title, story_html, moral_html, vocab, tts in stories:
    page = make_page(num, title, story_html, moral_html, vocab, tts)
    fname = f"reading-{num:03d}.html"
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(page)
    print(f"✅ {fname} – {title}")

print(f"\nDone! Generated {len(stories)} files.")
