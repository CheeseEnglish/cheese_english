#!/usr/bin/env python3
"""Generate reading-061 through reading-146 HTML files."""

import re, html as html_mod

# ── Word replacement map (archaic → modern) ──
REPLACEMENTS = {
    r'\bKid\b': 'Young Goat', r'\bKids\b': 'Young Goats',
    r'\bAss\b': 'Donkey', r'\bAsses\b': 'Donkeys',
    r'\bAss\'s\b': "Donkey's",
    r'\bCock\b': 'Rooster', r'\bCocks\b': 'Roosters',
    r'\bCock\'s\b': "Rooster's",
    r'\bTortoise\b': 'Turtle', r'\bTortoises\b': 'Turtles',
    r'\bTortoise\'s\b': "Turtle's",
    r'\bFilberts\b': 'Nuts', r'\bFilbert\b': 'Nut',
    r'\bWagoner\b': 'Cart Driver',
    r'\bGnat\b': 'Mosquito', r'\bGnats\b': 'Mosquitoes',
    r'\bSerpent\b': 'Snake', r'\bSerpents\b': 'Snakes',
    r'\bSerpent\'s\b': "Snake's",
    r'\bStag\b': 'Deer', r'\bStags\b': 'Deer',
    r'\bStag\'s\b': "Deer's",
    r'\bHare\b': 'Rabbit', r'\bHares\b': 'Rabbits',
    r'\bHare\'s\b': "Rabbit's",
    r'\bchanticleer\b': 'rooster',
}

def apply_replacements(text):
    for pat, repl in REPLACEMENTS.items():
        text = re.sub(pat, repl, text)
    return text

# ── Parse source file ──
with open('/mnt/user-data/uploads/d288333b-Aesops.txt', 'r') as f:
    src = f.read()

# Split into stories by finding ALL-CAPS titles
story_blocks = re.split(r"\n{2,}(?=[A-Z][A-Z '’,\-]+\n)", src)

stories_raw = {}
for block in story_blocks:
    lines = block.strip().split('\n')
    if not lines:
        continue
    # Title is first line(s) that are ALL CAPS
    title_lines = []
    body_start = 0
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped and re.match(r"^[A-Z][A-Z '’,\-\.]+$", stripped) and len(stripped) > 3:
            title_lines.append(stripped)
            body_start = i + 1
        else:
            break
    if not title_lines:
        continue
    title = ' '.join(title_lines).strip()
    # Clean up title
    title = re.sub(r'\s+', ' ', title)
    body = '\n'.join(lines[body_start:]).strip()
    if title and body and len(body) > 50:
        # Handle duplicate titles (like THE WOLF AND THE SHEPHERD appears twice)
        if title in stories_raw:
            stories_raw[title + ' (2)'] = body
        else:
            stories_raw[title] = body

# ── Extract story text and moral from body ──
def parse_story(body):
    """Extract paragraphs and moral from raw story body."""
    # Remove [Illustration...] lines
    body = re.sub(r'\[Illustration[^\]]*\]', '', body)
    # Find moral (italic text at end, marked with _..._)
    moral_match = re.findall(r'_([^_]+)_', body)
    moral = ''
    if moral_match:
        # Last italic line is usually the moral
        moral = moral_match[-1].strip()
        # Remove moral from body
        for m in moral_match:
            body = body.replace(f'_{m}_', '')

    # Clean up body into paragraphs
    body = body.strip()
    # Split into paragraphs
    paragraphs = re.split(r'\n\n+', body)
    clean_paras = []
    for p in paragraphs:
        p = ' '.join(p.split())  # normalize whitespace
        p = p.strip()
        if p and len(p) > 5:
            clean_paras.append(p)

    return clean_paras, moral

# ── TOC mapping: (toc_num, display_title, source_title_key) ──
TOC = [
    (61, "The Monkey and the Cat", "THE MONKEY AND THE CAT"),
    (62, "The Dogs and the Fox", "THE DOGS AND THE FOX"),
    (63, "The Dogs and the Hides", "THE DOGS AND THE HIDES"),
    (64, "The Rabbit, the Weasel, and the Cat", "THE RABBIT, THE WEASEL, AND THE CAT"),
    (65, "The Bear and the Bees", "THE BEAR AND THE BEES"),
    (66, "The Fox and the Leopard", "THE FOX AND THE LEOPARD"),
    (67, "The Heron", "THE HERON"),
    (68, "The Rooster and the Fox", "THE COCK AND THE FOX"),
    (69, "The Dog in the Manger", "THE DOG IN THE MANGER"),
    (70, "The Wolf and the Goat", "THE WOLF AND THE GOAT"),
    (71, "The Donkey and the Grasshoppers", "THE ASS AND THE GRASSHOPPERS"),
    (72, "The Mule", "THE MULE"),
    (73, "The Fox and the Goat", "THE FOX AND THE GOAT"),
    (74, "The Cat, the Rooster, and the Young Mouse", "THE CAT, THE COCK, AND THE YOUNG MOUSE"),
    (75, "The Wolf and the Shepherd", "THE WOLF AND THE SHEPHERD"),
    (76, "The Peacock and the Crane", "THE PEACOCK AND THE CRANE"),
    (77, "The Farmer and the Cranes", "THE FARMER AND THE CRANES"),
    (78, "The Farmer and His Sons", "THE FARMER AND HIS SONS"),
    (79, "The Two Pots", "THE TWO POTS"),
    (80, "The Goose and the Golden Egg", "THE GOOSE AND THE GOLDEN EGG"),
    (81, "The Fighting Bulls and the Frog", "THE FIGHTING BULLS AND THE FROG"),
    (82, "The Mouse and the Weasel", "THE MOUSE AND THE WEASEL"),
    (83, "The Farmer and the Snake", "THE FARMER AND THE SNAKE"),
    (84, "The Goatherd and the Wild Goats", "THE GOATHERD AND THE WILD GOATS"),
    (85, "The Spendthrift and the Swallow", "THE SPENDTHRIFT AND THE SWALLOW"),
    (86, "The Cat and the Birds", "THE CAT AND THE BIRDS"),
    (87, "The Dog and the Oyster", "THE DOG AND THE OYSTER"),
    (88, "The Astrologer", "THE ASTROLOGER"),
    (89, "Three Bullocks and a Lion", "THREE BULLOCKS AND A LION"),
    (90, "Mercury and the Woodman", "MERCURY AND THE WOODMAN"),
    (91, "The Frog and the Mouse", "THE FROG AND THE MOUSE"),
    (92, "The Fox and the Crab", "THE FOX AND THE CRAB"),
    (93, "The Snake and the Eagle", "THE SERPENT AND THE EAGLE"),
    (94, "The Wolf in Sheep's Clothing", "THE WOLF IN SHEEP'S CLOTHING"),
    (95, "The Bull and the Goat", "THE BULL AND THE GOAT"),
    (96, "The Eagle and the Beetle", "THE EAGLE AND THE BEETLE"),
    (97, "The Old Lion and the Fox", "THE OLD LION AND THE FOX"),
    (98, "The Man and the Lion", "THE MAN AND THE LION"),
    (99, "The Donkey and the Lap Dog", "THE ASS AND THE LAP DOG"),
    (100, "The Milkmaid and Her Pail", "THE MILKMAID AND HER PAIL"),
    (101, "The Wolf and the Shepherd", "THE WOLF AND THE SHEPHERD (2)"),
    (102, "The Goatherd and the Goat", "THE GOATHERD AND THE GOAT"),
    (103, "The Miser", "THE MISER"),
    (104, "The Wolf and the House Dog", "THE WOLF AND THE HOUSE DOG"),
    (105, "The Fox and the Hedgehog", "THE FOX AND THE HEDGEHOG"),
    (106, "The Bat and the Weasels", "THE BAT AND THE WEASELS"),
    (107, "The Quack Toad", "THE QUACK TOAD"),
    (108, "The Fox Without a Tail", "THE FOX WITHOUT A TAIL"),
    (109, "The Mischievous Dog", "THE MISCHIEVOUS DOG"),
    (110, "The Rose and the Butterfly", "THE ROSE AND THE BUTTERFLY"),
    (111, "The Cat and the Fox", "THE CAT AND THE FOX"),
    (112, "The Boy and the Nettles", "THE BOY AND THE NETTLE"),
    (113, "The Old Lion", "THE OLD LION"),
    (114, "The Fox and the Pheasants", "THE FOX AND THE PHEASANTS"),
    (115, "Two Travelers and a Bear", "TWO TRAVELERS AND A BEAR"),
    (116, "The Porcupine and the Snakes", "THE PORCUPINE AND THE SNAKES"),
    (117, "The Fox and the Monkey", "THE FOX AND THE MONKEY"),
    (118, "The Mother and the Wolf", "THE MOTHER AND THE WOLF"),
    (119, "The Flies and the Honey", "THE FLIES AND THE HONEY"),
    (120, "The Eagle and the Kite", "THE EAGLE AND THE KITE"),
    (121, "The Deer, the Sheep, and the Wolf", "THE STAG, THE SHEEP, AND THE WOLF"),
    (122, "The Animals and the Plague", "THE ANIMALS AND THE PLAGUE"),
    (123, "The Shepherd and the Lion", "THE SHEPHERD AND THE LION"),
    (124, "The Dog and His Reflection", "THE DOG AND HIS REFLECTION"),
    (125, "The Rabbit and the Turtle", "THE HARE AND THE TORTOISE"),
    (126, "The Bees and Wasps, and the Hornet", "THE BEES AND WASPS, AND THE HORNET"),
    (127, "The Lark and Her Young Ones", "THE LARK AND HER YOUNG ONES"),
    (128, "The Cat and the Old Rat", "THE CAT AND THE OLD RAT"),
    (129, "The Fox and the Crow", "THE FOX AND THE CROW"),
    (130, "The Donkey and His Shadow", "THE ASS AND ITS SHADOW"),
    (131, "The Miller, His Son, and the Donkey", "THE MILLER, HIS SON, AND THE ASS"),
    (132, "The Ant and the Dove", "THE ANT AND THE DOVE"),
    (133, "The Man and the Satyr", "THE MAN AND THE SATYR"),
    (134, "The Wolf, the Young Goat, and the Goat", "THE WOLF, THE KID, AND THE GOAT"),
    (135, "The Swallow and the Crow", "THE SWALLOW AND THE CROW"),
    (136, "Jupiter and the Monkey", "JUPITER AND THE MONKEY"),
    (137, "The Lion, the Donkey, and the Fox", "THE LION, THE ASS, AND THE FOX"),
    (138, "The Lion's Share", "THE LION'S SHARE"),
    (139, "The Mole and his Mother", "THE MOLE AND HIS MOTHER"),
    (140, "The North Wind and the Sun", "THE NORTH WIND AND THE SUN"),
    (141, "The Rabbit and His Ears", "THE HARE AND HIS EARS"),
    (142, "The Wolves and the Sheep", "THE WOLVES AND THE SHEEP"),
    (143, "The Fox and the Rooster", "THE COCK AND THE FOX (2)"),
    (144, "The Donkey in the Lion's Skin", "THE ASS IN THE LION'S SKIN"),
    (145, "The Fisherman and the Little Fish", "THE FISHERMAN AND THE LITTLE FISH"),
    (146, "The Fighting Roosters and the Eagle", "THE FIGHTING COCKS AND THE EAGLE"),
]

# ── Vocabulary for each story ──
VOCAB = {
    61: [("companion","동반자"),("chestnut","밤"),("paw","발"),("singe","그을리다"),("snatch","낚아채다"),("profit","이익")],
    62: [("hide","가죽"),("float","떠다니다"),("swift","빠른"),("current","물살"),("dare","감히 ~하다"),("feast","잔치")],
    63: [("hides","가죽"),("river","강"),("downstream","하류로"),("starve","굶다"),("foolish","어리석은"),("satisfy","만족시키다")],
    64: [("weasel","족제비"),("burrow","굴"),("dispute","분쟁"),("settle","해결하다"),("crafty","교활한"),("seize","붙잡다")],
    65: [("swarm","떼"),("beehive","벌집"),("sting","쏘다"),("honey","꿀"),("revenge","복수"),("flee","달아나다")],
    66: [("leopard","표범"),("spots","점무늬"),("beauty","아름다움"),("boast","자랑하다"),("inner","내면의"),("wit","재치")],
    67: [("heron","왜가리"),("snail","달팽이"),("minnow","작은 물고기"),("dainty","맛있는"),("fussy","까다로운"),("starve","굶주리다")],
    68: [("roost","횃대"),("embrace","껴안다"),("celebrate","축하하다"),("suspicious","의심 많은"),("trickster","사기꾼"),("outwit","속이다")],
    69: [("manger","구유"),("hay","건초"),("cattle","소"),("selfish","이기적인"),("snarl","으르렁거리다"),("grudge","시기하다")],
    70: [("cliff","절벽"),("browse","풀을 뜯다"),("appetite","식욕"),("pretend","~인 척하다"),("generous","너그러운"),("invitation","초대")],
    71: [("grasshopper","베짱이"),("chirp","지저귀다"),("admiration","감탄"),("nectar","꿀"),("dew","이슬"),("foolish","어리석은")],
    72: [("mule","노새"),("vigorous","활기찬"),("prance","뛰어다니다"),("harness","마구"),("pedigree","혈통"),("downhearted","풀이 죽은")],
    73: [("well","우물"),("thirsty","목마른"),("crafty","교활한"),("leap","뛰다"),("cautious","조심스러운"),("plight","곤경")],
    74: [("creature","생물"),("fearful","무서운"),("monster","괴물"),("velvety","벨벳 같은"),("modest","겸손한"),("appearance","외모")],
    75: [("prowl","어슬렁거리다"),("flock","양 떼"),("shepherd","양치기"),("wicked","사악한"),("trust","신뢰하다"),("errand","심부름")],
    76: [("peacock","공작새"),("crane","두루미"),("vanity","허영심"),("gorgeous","화려한"),("soar","높이 날다"),("freedom","자유")],
    77: [("plow","쟁기질하다"),("sow","씨를 뿌리다"),("sling","투석기"),("scare","겁주다"),("grain","곡식"),("measures","조치")],
    78: [("treasure","보물"),("estate","토지"),("generations","세대"),("spare","아끼다"),("harvest","수확"),("industry","근면")],
    79: [("brass","놋쇠"),("clay","점토"),("fragile","깨지기 쉬운"),("shatter","산산이 부수다"),("companion","동료"),("equal","동등한")],
    80: [("goose","거위"),("golden","금의"),("glittering","반짝이는"),("impatient","참을성 없는"),("precious","귀중한"),("greed","탐욕")],
    81: [("bull","황소"),("marsh","습지"),("furiously","맹렬히"),("trample","짓밟다"),("hoofs","발굽"),("suffer","고통받다")],
    82: [("squeeze","짜내다"),("basket","바구니"),("gorge","게걸스럽게 먹다"),("groan","신음하다"),("sympathy","동정"),("greediness","탐욕")],
    83: [("bosom","품"),("revive","되살아나다"),("deadly","치명적인"),("bite","물다"),("pity","연민"),("scoundrel","악당")],
    84: [("goatherd","염소치기"),("cave","동굴"),("shelter","피난처"),("scamper","종종걸음치다"),("complain","불평하다"),("unwise","현명하지 못한")],
    85: [("spendthrift","낭비가"),("swallow","제비"),("fortune","재산"),("reputation","평판"),("frost","서리"),("shiver","떨다")],
    86: [("spectacles","안경"),("ailing","아픈"),("solicitude","걱정"),("medicine","약"),("shun","피하다"),("quack","돌팔이")],
    87: [("oyster","굴"),("greedy","욕심 많은"),("swallow","삼키다"),("twinkling","순식간"),("haste","서두름"),("repent","후회하다")],
    88: [("astrologer","점성술사"),("gaze","응시하다"),("slippery","미끄러운"),("claw","할퀴다"),("attention","주의"),("pretend","~인 척하다")],
    89: [("bullock","황소"),("quarrel","싸움"),("horns","뿔"),("separate","분리된"),("unity","단결"),("proceed","진행하다")],
    90: [("woodman","나무꾼"),("axe","도끼"),("pool","연못"),("golden","금의"),("silver","은의"),("honesty","정직")],
    91: [("frog","개구리"),("reed","갈대"),("companion","동반자"),("treacherous","배신하는"),("hawk","매"),("deceit","속임")],
    92: [("crab","게"),("meadow","초원"),("stroll","산책하다"),("briny","짠"),("content","만족하는"),("twinkling","순식간")],
    93: [("snake","뱀"),("eagle","독수리"),("coil","감다"),("poison","독"),("kindness","친절"),("savior","구원자")],
    94: [("sheep","양"),("clothing","옷"),("disguise","변장하다"),("pasture","목초지"),("slaughter","도살"),("deceit","속임")],
    95: [("bull","황소"),("goat","염소"),("escape","탈출하다"),("insult","모욕"),("submit","굴복하다"),("cowardly","비겁한")],
    96: [("beetle","딱정벌레"),("eagle","독수리"),("pounce","덮치다"),("disrespect","무례"),("implore","간청하다"),("avenge","복수하다")],
    97: [("cave","동굴"),("pretend","~인 척하다"),("cautious","조심스러운"),("sympathy","동정"),("footprint","발자국"),("warning","경고")],
    98: [("statue","조상"),("superior","우월한"),("strength","힘"),("quarrel","말다툼"),("point of view","관점"),("boast","자랑하다")],
    99: [("lap dog","애완견"),("favorite","총애받는"),("jealous","질투하는"),("clatter","덜컥거리다"),("bray","나귀 울음소리"),("foolishness","어리석음")],
    100: [("milkmaid","우유 짜는 아가씨"),("pail","양동이"),("churn","(버터를) 만들다"),("hatch","부화하다"),("scornfully","경멸하며"),("pride","자만")],
    101: [("lurk","숨어 있다"),("feast","잔치"),("roast","구운"),("condemn","비난하다"),("enjoyment","즐거움"),("muttered","중얼거렸다")],
    102: [("goatherd","염소치기"),("stray","길을 잃다"),("clover","클로버"),("horn","뿔"),("obey","복종하다"),("hid","숨기다")],
    103: [("miser","구두쇠"),("treasure","보물"),("bury","묻다"),("thief","도둑"),("grief","슬픔"),("possession","소유물")],
    104: [("collar","목걸이"),("chain","쇠사슬"),("liberty","자유"),("tidbit","맛있는 것"),("fawn","아첨하다"),("miserable","비참한")],
    105: [("hedgehog","고슴도치"),("exhausted","지친"),("swarm","떼"),("disturb","방해하다"),("greedy","탐욕스러운"),("evil","악")],
    106: [("bat","박쥐"),("weasel","족제비"),("sworn","맹세한"),("enemy","적"),("feather","깃털"),("adapt","적응하다")],
    107: [("quack","돌팔이"),("cure","치료하다"),("profession","직업"),("blotchy","얼룩진"),("rheumatic","류머티즘의"),("mend","고치다")],
    108: [("trap","덫"),("bushy","덥수룩한"),("tail","꼬리"),("tribe","무리"),("persuade","설득하다"),("useless","쓸모없는")],
    109: [("mischievous","장난꾸러기의"),("clog","나무토막"),("annoy","귀찮게 하다"),("disgraceful","수치스러운"),("notoriety","악명"),("fame","명성")],
    110: [("butterfly","나비"),("rose","장미"),("constancy","변함없음"),("vow","맹세"),("flatter","아첨하다"),("jealous","질투하는")],
    111: [("trick","꾀"),("sackful","한 자루 가득"),("hound","사냥개"),("burrow","굴"),("common sense","상식"),("cunning","교활함")],
    112: [("nettle","쐐기풀"),("sting","쏘다"),("grasp","움켜쥐다"),("firmly","단단히"),("silk","비단"),("might","힘")],
    113: [("worn","닳은"),("limbs","팔다리"),("pitiful","불쌍한"),("gasp","헐떡이다"),("trample","짓밟다"),("defenseless","무방비의")],
    114: [("pheasant","꿩"),("moonlight","달빛"),("caper","익살스러운 짓"),("giddy","어지러운"),("daze","멍하게 하다"),("victim","희생자")],
    115: [("companion","동행"),("savage","사나운"),("snuff","코를 킁킁거리다"),("desert","버리다"),("misfortune","불행"),("friendship","우정")],
    116: [("porcupine","고슴도치"),("quill","가시"),("prick","찌르다"),("consent","동의하다"),("escort","배웅하다"),("politely","공손하게")],
    117: [("ruler","지배자"),("elect","선출하다"),("grimace","찡그린 표정"),("greedy","욕심 많은"),("trap","덫"),("qualities","자질")],
    118: [("prowl","어슬렁거리다"),("cottage","오두막"),("prospect","전망"),("delighted","기뻐하는"),("barely","가까스로"),("believe","믿다")],
    119: [("jar","항아리"),("upset","뒤엎다"),("sticky","끈적이는"),("gorge","게걸스럽게 먹다"),("smear","범벅으로 만들다"),("greedy","탐욕스러운")],
    120: [("kite","솔개"),("eagle","독수리"),("woebegone","수심 가득한"),("provide","부양하다"),("talon","발톱"),("promise","약속")],
    121: [("deer","사슴"),("measure","분량"),("swift","빠른"),("surety","보증인"),("security","담보"),("collect","징수하다")],
    122: [("plague","역병"),("sacrifice","희생"),("confess","고백하다"),("devour","게걸스럽게 먹다"),("culprit","범인"),("innocent","무고한")],
    123: [("shepherd","양치기"),("missing","사라진"),("boastfully","허풍 떨며"),("vow","맹세"),("sacrifice","제물"),("thief","도둑")],
    124: [("reflection","비친 모습"),("butcher","정육점 주인"),("footbridge","인도교"),("greedy","욕심 많은"),("sprang","뛰어들었다"),("foolish","어리석은")],
    125: [("race","경주"),("mock","조롱하다"),("steady","꾸준한"),("swift","빠른"),("nap","낮잠"),("overtake","따라잡다")],
    126: [("wasp","말벌"),("hornet","장수말벌"),("hollow","빈"),("witness","증인"),("counsel","변호인"),("ability","능력")],
    127: [("lark","종달새"),("wheat","밀"),("reap","수확하다"),("harvest","수확"),("delay","지체"),("self-help","자조")],
    128: [("pounce","덮치다"),("whisker","수염"),("flour","밀가루"),("timidly","소심하게"),("celebrate","축하하다"),("wisest","가장 현명한")],
    129: [("crow","까마귀"),("beak","부리"),("cheese","치즈"),("flatter","아첨하다"),("suspicion","의심"),("caw","까악 울다")],
    130: [("shadow","그림자"),("hire","고용하다"),("quarrel","다투다"),("substance","실체"),("shade","그늘"),("heels","뒤꿈치")],
    131: [("miller","방앗간 주인"),("market","시장"),("foolishness","어리석음"),("merchant","상인"),("vex","짜증나게 하다"),("please","기쁘게 하다")],
    132: [("ant","개미"),("dove","비둘기"),("brook","시내"),("straw","지푸라기"),("cling","매달리다"),("kindness","친절")],
    133: [("satyr","사티로스"),("comrade","동료"),("porridge","죽"),("blow","불다"),("trust","신뢰"),("breath","숨결")],
    134: [("password","암호"),("latch","빗장을 걸다"),("lurk","숨어 있다"),("shadow","그림자"),("feature","특징"),("surety","확인")],
    135: [("swallow","제비"),("plumage","깃털"),("downy","솜털 같은"),("stiff","뻣뻣한"),("pride","자부심"),("fair-weather","좋을 때만의")],
    136: [("Jupiter","제우스"),("contest","대회"),("prize","상"),("creature","생물"),("blind","눈먼"),("darling","사랑스러운 아이")],
    137: [("spoil","전리품"),("divide","나누다"),("rage","분노"),("portion","몫"),("edging","슬금슬금"),("misfortune","불행")],
    138: [("share","몫"),("divide","나누다"),("comrade","동료"),("claw","발톱"),("growl","으르렁거리다"),("mighty","강력한")],
    139: [("mole","두더지"),("blind","눈먼"),("conceit","자만"),("frankincense","유향"),("pebble","조약돌"),("sense","감각")],
    140: [("north wind","북풍"),("cloak","외투"),("blast","돌풍"),("warmth","온기"),("gentle","부드러운"),("persuasion","설득")],
    141: [("ears","귀"),("horns","뿔"),("command","명령"),("domain","영역"),("shadow","그림자"),("reputation","평판")],
    142: [("wolves","늑대들"),("hostility","적대감"),("persuade","설득하다"),("fooled","속은"),("feast","잔치"),("foe","적")],
    143: [("rooster","수탉"),("trap","덫"),("stumble","걸려 넘어지다"),("gnaw","갉다"),("wicked","사악한"),("aid","도움")],
    144: [("skin","가죽"),("disguise","변장"),("amuse","즐겁게 하다"),("bray","나귀 울음소리"),("deceive","속이다"),("appearance","외모")],
    145: [("fisherman","어부"),("spare","살려두다"),("fry","작은 물고기"),("basket","바구니"),("gain","이득"),("promise","약속")],
    146: [("farmyard","농장 마당"),("battle","전투"),("victory","승리"),("pride","교만"),("swoop","급강하하다"),("rival","경쟁자")],
}


def make_page(num, title, story_html, moral_html, vocab_rows, tts_text):
    """Generate a reading page HTML file."""
    prev_num = num - 1
    next_num = num + 1

    # Nav links
    back_href = f'reading-{prev_num:03d}.html'
    if next_num <= 146:
        next_href = f'reading-{next_num:03d}.html'
        next_link = f'<a class="nx" href="{next_href}" style="box-sizing:border-box;height:36px;padding:0 18px;display:inline-flex;align-items:center;justify-content:center;gap:4px;font-family:\'Fredoka\',\'Noto Sans KR\',sans-serif;font-size:13px;font-weight:600;color:#6B4E37;background:linear-gradient(180deg,#FFF8EE 0%,#F5EBDA 100%);border:2px solid #E8D5B0;border-radius:18px;text-decoration:none;line-height:1;white-space:nowrap">Next &#9654;</a>'
    else:
        next_link = '<span style="width:80px"></span>'

    title_esc = html_mod.escape(title, quote=True)
    tts_esc = html_mod.escape(tts_text, quote=True)

    vocab_html = ''
    for en, kr in vocab_rows:
        vocab_html += f'<tr><td class="en">{html_mod.escape(en)}</td><td class="kr">{html_mod.escape(kr)}</td></tr>\n'

    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light only">
<title>Reading {num} – {title_esc}</title>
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
<a class="bk" href="{back_href}" style="box-sizing:border-box;height:36px;padding:0 18px;display:inline-flex;align-items:center;justify-content:center;gap:4px;font-family:'Fredoka','Noto Sans KR',sans-serif;font-size:13px;font-weight:600;color:#6B4E37;background:linear-gradient(180deg,#FFF8EE 0%,#F5EBDA 100%);border:2px solid #E8D5B0;border-radius:18px;text-decoration:none;line-height:1;white-space:nowrap">&#9664; Back</a>
<a class="logo" href="index.html#reading" target="_top" style="flex:1;height:36px;display:inline-flex;align-items:center;justify-content:center;gap:6px;font-weight:700;color:#27AE60;font-size:16px;text-decoration:none;padding:0;background:none;border:none"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#27AE60" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>Reading</a>
{next_link}
</nav>

<div class="sheet">
<div class="pg">
<div class="pfoot"><span>&#169; Cheese English. All rights reserved.</span></div>

<header class="rh">
<div class="rh-tag">READING<b>{num}</b></div>
<div class="rh-t">
<h1>{title_esc}</h1>
<div class="rsub" style="display:flex;align-items:center;gap:8px">Aesop&#39;s Fables<span style="flex:1"></span>
<div class="audio-bar" data-say="{tts_esc}"><button class="ab-play" onclick="abPlay(this)" aria-label="Play"><svg viewBox="0 0 12 12"><path d="M3 1.5v9l7.5-4.5z" fill="#fff"/></svg></button><div class="ab-track"><div class="ab-track-fill"></div></div><span class="ab-time">0:00</span></div>
</div>
</div>
</header>

<div class="story-img"><img src="reading_img/reading-{num:03d}.png" alt="{title_esc}" onerror="this.parentElement.style.display='none'"></div>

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


def bold_vocab_words(text, vocab_words):
    """Add <b> tags around vocabulary words in the story text."""
    bolded = set()
    for word in vocab_words:
        if word in bolded:
            continue
        # Bold only the first occurrence of each word (case-insensitive)
        # Handle multi-word phrases
        pattern = re.compile(r'\b(' + re.escape(word) + r')\b', re.IGNORECASE)
        match = pattern.search(text)
        if match:
            # Only bold the first occurrence
            start, end = match.span()
            text = text[:start] + '<b>' + text[start:end] + '</b>' + text[end:]
            bolded.add(word)
    return text


# ── Generate all files ──
count = 0
errors = []

for num, display_title, source_key in TOC:
    if source_key not in stories_raw:
        errors.append(f"  #{num}: source '{source_key}' not found")
        continue

    body = stories_raw[source_key]
    paragraphs, moral = parse_story(body)

    if not paragraphs:
        errors.append(f"  #{num}: no paragraphs extracted")
        continue

    # Apply word replacements to paragraphs and moral
    paragraphs = [apply_replacements(p) for p in paragraphs]
    moral = apply_replacements(moral)

    # Get vocabulary
    vocab = VOCAB.get(num, [])
    vocab_words = [v[0] for v in vocab]

    # Build story HTML with bold vocab words
    story_parts = []
    for p in paragraphs:
        p_bolded = bold_vocab_words(p, vocab_words)
        story_parts.append(f'<p>{p_bolded}</p>')
    story_html = '\n\n'.join(story_parts)

    # Moral HTML - bold key word if present
    moral_html = moral
    for w in vocab_words:
        pat = re.compile(r'\b(' + re.escape(w) + r')\b', re.IGNORECASE)
        if pat.search(moral_html):
            moral_html = pat.sub(r'<b>\1</b>', moral_html, count=1)
            break

    # TTS text (plain text, no HTML)
    tts_parts = [display_title + '.']
    for p in paragraphs:
        # Remove any HTML tags for TTS
        clean = re.sub(r'<[^>]+>', '', p)
        tts_parts.append(clean)
    tts_parts.append(moral)
    tts_text = ' '.join(tts_parts)

    # Generate file
    html_content = make_page(num, display_title, story_html, moral_html, vocab, tts_text)

    filename = f'reading-{num:03d}.html'
    with open(filename, 'w') as f:
        f.write(html_content)

    count += 1

print(f"Generated {count} files (reading-061 ~ reading-146)")
if errors:
    print("Errors:")
    for e in errors:
        print(e)
