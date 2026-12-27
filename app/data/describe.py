"""What a painting shows, in one or two plain sentences, made by rule from the text it was painted from.
That text holds {NAMES} of people and {BLOCKS} (a place, a crowd, an instruction to the painter). A block becomes a short noun phrase, or nothing if it is an instruction.
tables/phrases.json mends a short phrase or a person's name where the rule gives a poor one; tables/descriptions.json holds the texts written by looking at the painting, and those go first."""
import re
MAX=230
ADJ=set('''well-built well-off well-tended well-dressed two-storey one-storey one-roomed richly-dressed hard-hearted sun-darkened thick-set half-built half-open back evil bright loose hooded tired visible towering flat straight long pitched red orange yellow green low old stocky vast squat broad thin enormous young big plain wide short lean immense bulky strong level high bare unburnt dark soft small heavy quiet still brown gentle sturdy calm grey blue thick round narrow tall uncovered rough clear stout beardless streaked white peeled open swift ochre tiny slim handsome slender lithe deep dry crumpled cool worn sleek sickly ugly plump cracked bearded warm dusty pale kind beautiful massive knotted slight horned unmarked closed shaven fine raised huge healthy clean dull wrinkled honest full bareheaded dense wiry large drooping smooth solid arched hard blank mature great giant square rounded shining grave rocky curled steep curved folded stony light scarlet dignified uncut upright empty hot sharp black exhausted torn dim shabby ripe legged new hardy poor balding lined pregnant bald fat crooked stately cold stiff anxious coarse neat rich gigantic brutal sheer grim ancient grown solemn barefoot foreign crude sleeved oiled simple squared haughty wild leafless ploughed stern puffy cropped crimson gaunt proud soaked shapeless burly striped pointed worried scarred fringed fair steady slow careless whitewashed sunburnt creamy bristly sloping freckled trimmed lively muddy ragged tidy wavy walled gnarled sorrowful gleaming bent sudden stretched browned serious coloured friendly grizzled compact gilded leathery tanned undyed courteous free shallow splendid noble pure fresh sleeveless weathered damp tangled wet flushed tremendous blazing bleached wounded spacious blackened hazy glowing shaded rutted dry silent windowless careworn reddish golden tawny silver-grey sandy bleak shady lonely withered wise kindly crude large single wooden little unhewn well-kept clean-shaven sun-browned sun-burnt weather-beaten broad-shouldered dark-haired hard-faced dim'''.split())
VERB=set('''sets strews demands consults consult nudges scolds scold hugs hug lashes lash strokes stirs stir stitches feast feasts mock mocks jeer jeers scoop scoops empty empties shoulder pant pants rub rubs squeeze squats squat slump slumps wander wanders search dig bite bites chew stroke smell smells sniff sniffs sway sways tower steer steers row rows splash splashes smoke smokes shimmer shimmers gleam gleams sparkle sparkles rattle bubble bubbles roar roars howl howls snarl snarls growl growls bark barks peck pecks nibble nibbles sprout sprouts bloom blooms wither withers tremble trembles shudder shudders gape gapes gesture gestures signal signals applaud argue argues debate discuss discusses murmur murmurs sigh sighs sob sobs scream screams yell yells cry call mutter mutters recognize recognizes accept accepts refuse refuses obey obeys follow announce announces explain explains order orders command commands bless blesses anoint anoints wash washes dip dips place places thrust thrusts present presents limp limps question questions sprinkle stands sits kneels walks holds lies looks comes speaks bends leans bows runs crouches climbs leads falls steps turns lifts rides strides hurries carries goes marches listens listen waits pours presses spreads stretches fills reaches moves rises raises puts lays takes gives pushes grips stops shakes watches hangs breaks stares streams faces strikes sinks throws rests wades pulls draws opens flees burns nods whispers passes sleeps counts brings leaps sweeps floods closes drags touches beats makes works waves laughs starts sings calls rushes stumbles cuts lets flies crosses stoops slips embraces drinks greets settles covers leaves staggers travels answers clings lowers wakes kneads asks acts enters lever planes swings wipes directs keeps towers beckons shrugs shrinks rolls gathers claps shines hears sends meets sails gets blazes floats drops arrives folds pleads begins hides shows returns buries crawls wraps guides grieves invites seizes tightens pursues surrounds charges cowers surges trots hastens winds snatches whirls pauses offers tilts catches does clutches tells reads plays searches hovers digs saws stays straightens prays wants says writes tosses cries shields flings scrapes sprinkles trudges slides teaches splits remains receives wears smiles understands sees weighs supports dwells belongs knows binds offers strokes thinks inclines examines squeezes recites ducks thanks feels dries casts admires wrings shades builds storms paces peers guards helps weeps fasten fastens slings loads ties sews weaves grinds sweats heaps heaves lights points
advances advance retreat retreats withdraw withdraws beg begs glow glows blast blasts tramp tramps swarm swarms loom looms gaze gazes smile weigh join joins rein bargains dig work plough ploughs plant sort sorts polish polishes stitch stitches scatter scatters burst bursts gather recline reclines wail wails rejoice nap doze dozes chat ladle ladles unload unloads tend tends roast roasts carve carves chisel hammer hammers beat chop chops hoist hoists drag haul hauls block blocks aim aims shoot shoots hurl hurls slip burst peer peers glide glides soar soars nestle perch perches paw paws gallop gallops sit stand kneel walk hold lie look come speak bend lean bow run crouch climb lead fall step turn lift ride stride hurry carry go march wait pour press spread stretch fill reach move rise raise put lay take give push grip stop shake watch hang break stare stream face strike sink throw rest wade pull draw open flee burn flutter flutters nod whisper pass sleep count bring leap sweep flood close drag touch beat make work wave laugh start sing call rush stumble cut let fly cross stoop slip embrace drink greet settle cover leave stagger travel answer cling lower wake eat haul dance creep swing flow gather clap shine hear send meet sail get blaze drop arrive fold plead begin hide show return bury crawl wrap invite seize tighten pursue surround charge cower surge trot fight crowd throng shout graze file follow follows load tie weep barter bargain pile drive drives blow blows plant dig huddle trudge help cheer mourn quarrel wrestle grind sew serve camp scatter bar bars
is are has have was had'''.split())
PREP='in on at beside before under near by inside behind between among around round along above over across through outside against from out into below beneath down up beyond within onto toward towards amid far high deep low halfway'.split()
NEG=re.compile(r"^(no|not|nobody|nothing|none|neither|never|without|only|exactly|just|every|everyone|everything|all|both hands|the other hand|apart from|there (is|are) (no|only|nothing|exactly))\b",re.I)
VIEW=r"(an? )?((very|quite|extreme|rather|fairly|slightly|a little|close|closer|wide|medium|low|high|side|front|full|long|panoramic|bird's-eye|eye-level|ground-level|three-quarter|two|serene|upward|downward|low-angle|high-angle|aerial|general|lamplit|night|over-the-shoulder|medium-\w+)[ ,-]+){0,6}(view|shot|two-shot|close-up|closeup|portrait|composition|framing|angle)s?\b"
CAMERA=re.compile("^("+VIEW+r"|(very )?(close|medium|wide|low|high)( (close|wide))?(?=$|[.:,] ?(head|from|looking|low|high|seen|in|at)?)|(close|medium|wide) (from|in|at) (the side|front|above|below)|(close|medium)\b(?= in profile)|(head|chest|face)( and| to) (chest|shoulders|waist)|filling the|silhouettes|(a )?(square|round|low|high)?,? ?(clear |hard |soft |bright |dim |warm |cold |grey |golden |first |last |morning |evening |midday |noon |night )*light\b[^,]{0,12}\.?$)",re.I)
LOOKS=re.compile(r"^((it|he|she|they|the (scene|two|men|place|group|whole)) (is|are) )?(seen|viewed|shown|framed|cropped|looking (down|up|across|along|straight|from)|head and shoulders|painted|remembered|imagined|as (a|an|if) |landscape|lit |scene|busy|strong movement)",re.I)
BAD=re.compile(r"\b(no|not|nobody|nothing|only|never|cannot|picture|frame|without|neither|background|foreground|exactly|sheet|scene|view|light is|visible|seen|shown|painted|blurred|wears|wear)\b")
NAMES={}; PHRASES={}   # filled by words.py from tables/phrases.json
def cap(s): return s[:1].upper()+s[1:]
def name(n):
    n=re.sub(r', which is .*$','',n).strip(' ,')
    return NAMES.get(n,n)
def short(b):
    """a block of the painter's text as a short noun phrase; '' if it is an instruction"""
    b=re.sub(r'^exactly (?=[a-z]+ )','',re.sub(r'\s+',' ',b).strip())
    if NEG.match(b) or re.match(r"(he|she|it|they|his|her|their|the) .{0,40}\b(is|are|wears?|has|have|stays?|comes?|falls?|must|may|looks?|stand|stands)\b",b.split(',')[0],re.I) and b[:1].isupper() or re.match(r"(behind|the (picture|light|background|whole|image)|painted|landscape|grave and|solemn|remembered|indoors: |night, dark|around and)",b,re.I): return ''
    h=re.split(r'[;.:(]',b)[0].strip(' ,'); h=re.sub(r',? (exactly )?(as )?(seen|shown|viewed) (from|exactly|at|in|on|so|far)\b.*$','',h); c=h.split(', '); o=c[0]; i=1
    while i<len(c) and (o.split()[-1].lower().split('-')[-1] in ADJ or o.split()[-1].lower() in ADJ or len(o.split())<2 and not o[:1].isupper() and not re.search(r's$|men$|people$|folk$',o)): o+=', '+c[i]; i+=1
    for cut in (r' (whose|which|that|who|so that|as if|on which|in which|from which|without)\b.*$',r' (with|in|of about|of nearly|of at least|wearing|holding|dressed|paved|enclosed|made|covered|hung|lined|built|set|standing|lying)\b.*$',r' (of|between|above|beside|on|at|under|before|against|along|among|from|and)\b.*$'):
        if len(o.split())>(7 if cut[2]=='w' and 'whose' in cut else 8):
            p=re.sub(cut,'',o)
            if len(p.split())>1 and p.split()[-1].lower() not in ADJ and p.split()[0].lower() not in PREP: o=p
    if o.strip(' ,') and o.split()[0].lower() in PREP and len(o.split())>8: o=re.sub(r' (with|between plain|between low|crossed by|and a) .*$','',o)
    o=re.sub(r",? (about |nearly )?as (long|tall|large|big|high|thick) as .*$| with ([\w-]+ )*(skin|muzzle)\b.*$| (between|of) (about |some )?(\w+ )?(twenty|thirty|forty|fifty|sixty|seventy|eighteen|two|six)(-\w+)?( (and|to) [\w-]+)?$| of (different|every|all|middle) ages?$| of (ordinary )?(natural|ordinary) size$| in the first century\b|(?<= )first-century | ordinary(?= )| about \w+ (weeks|years) old$| without age$",'',o)
    o=re.sub(r"(,? (which|that|so that|and is|and are))?,? (cut|cut out|filled|filled from within|wrapped|wrapped completely|wrapped tightly|wrapped in a soft|tied|spread|crowded|coming|growing|walking|hollowed|woven|woven all|hanging|ripped|in patched|falls|shines|sitting|living among them|complete|the size|twice the height|many times the height|with cream|with bread|like|for|speckled birds|swelling|drawn)$",'',o)
    m=re.match(r"^(an? |one |two |the |inside an? |inside the |in an? |on an? |at the |)((?:[\w-]+, )+)([\w-]+ .*)$",o) # at most two adjectives in a row
    if m and all(x.split('-')[-1] in ADJ or x in ADJ for x in m[2].lower().strip(' ,').split(', ')):
        w=[x for x in m[2].strip(' ,').split(', ') if x not in ('plain','simple','single','ordinary','sturdy','unglazed')]; o=m[1]+(w[-1]+', ' if w else '')+m[3]
    o=re.sub(r'^one (?!of\b)(single )?',lambda m:'a ',o); o=re.sub(r'^((?:inside |in |on )?an?|the|two|small|small,) plain (?!(?:of|at|near|in|before|between|under|with|inside|and|far) )(?=\w+ \w)',r'\1 ',o)
    o=re.sub(r'\ba (?=[aeio]|un)(?!one)','an ',o); o=re.sub(r'\ban (?=[^aeiou\W])(?!hour|hon)','a ',o)
    o=re.sub(r"( (in|with|on|under|between|out of|made of|full of|of))?( (a|an|the|his|two|very))?( (even|patched|low|burnt|ruddy|richly|short|sweat-stained|rough|dark))?$",lambda m:'' if m[1] or m[4] else m[0],o)
    o=o.strip(' ,'); return PHRASES.get(o,o)
AMB=set('feast empty shoulder pants rub search bite stroke smell row rows smoke bubble roar bark signal signals order orders command commands cry call gleam gesture gestures wash bloom blooms argue pant place places present presents limp question questions retreat work polish join joins block blocks aim plant smile hammer roast roasts carve chop gaze blast beat burst perch advance sort sorts faces waves steps lights works watches rests looks turns bars files loads storms points plants heaps ties slings guards shields winds helps streams shows drops beats calls falls drives blows plays flows floats saws charges offers builds cuts covers strokes hands covers levers planes rolls holds rides walks runs leads wants touches peers paces stops stays splits castes sails count light point face step wave work watch rest look turn bar file load storm plant heap tie sling guard shield wind help stream show drop beat call fall drive blow play flow charge offer cut cover stroke lever roll hold ride walk run lead stop stay split sail set lay close open press fill ring crowd camp lower long dance march slip leave leaves lie lies cross crosses drink drinks start cling burn stand climb strike sweep surge bend low settle huddle throng barter bargain gather bind tear lay kneel grind sew dig'.split())
B0={w[:-2] if re.search(r'(ch|sh|ss|x)es$',w) else w[:-1] for w in VERB if w.endswith('s') and len(w)>4 and not w.endswith(('ies','ss'))}-VERB-set('hal thi'.split()); VERB|=B0; AMB|=B0
S0={w+('es' if re.search(r'(ch|sh|ss|x|o)$',w) else 's') if not re.search(r'[^aeiou]y$',w) else w[:-1]+'ies' for w in VERB if not w.endswith('s') and len(w)>2 and w not in ('are','has','have','had','was','were')}-VERB; VERB|=S0; AMB|=S0
DET=set("a an the his her its their two three four five six seven eight nine ten twelve one some many few several of in on at with and or every each this that no old young great small big long both other another more red white grey dark green golden black blue brown first second last low high wide".split())
def verbs(s):
    """does the text hold a finite verb? words that can also be nouns count only where no article, number or adjective stands before them"""
    w=re.findall(r"[A-Za-z'-]+",s.replace('⟦',' ').replace('⟧',' ')); 
    for i,x in enumerate(w):
        if x in VERB and i and (x not in AMB or w[i-1].lower() not in DET and w[i-1].lower() not in ADJ and w[i-1].lower() not in PREP): return True
    return False
def plural(s):
    s=re.sub(r"[⟦⟧]",'',s)
    if re.match(r'(Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten|Several|Many|Some) ',s) and not re.match(r'(Many|Some) a ',s): return True
    if re.search(r"(^|'s? |\b(two|both) )([\w-]+,? )*(hands|eyes|arms|feet|fingers|legs)$",re.split(r' (?:of|in|with|on|at|from|under|behind|before) ',s)[0]): return True
    h=re.split(r' (?:of|in|with|on|at|from|under|behind|before|beside|and) ',s)[0].strip()
    return bool(re.search(r' and ',s) and not re.search(r' (of|in|with) .* and ',s)) or bool(re.search(r"(?<![s'])s$|men$|people$|children$|sheep$|feet$|cattle$",h)) and not re.match(r'(a|an|one)\b',h,re.I) and not re.search(r'(outdoors|indoors|always)$',h) and not re.search(r'\b[A-Z][a-z]+(?<!ite)(?<!ine)(?<!ian)(?<!ean)s$|the Jordan',h)
PLACE=re.compile(r"^("+'|'.join(PREP)+r")\b",re.I)
TIME=[(r'(deep |late |dark )?night(fall)?','at night'),(r'(at )?(dusk|twilight)','at dusk'),(r'(golden |late |early |warm |quiet )*evening( light)?','in the evening'),(r'(first |grey |early )*(dawn|daybreak)|(first|early|grey) (grey )?(day)?light','at dawn'),(r'(early |bright |clear |cool )*(morning)( light)?','in the morning'),(r'sunset','at sunset'),(r'sunrise','at sunrise'),(r'(late )?afternoon','in the afternoon'),(r'midday|noon','at noon')]
def when(l):
    """a lead such as "Night by a river" as "at night by a river"; '' if it tells no time"""
    for a,b in TIME:
        m=re.match(r'^(%s)(?= (%s)\b|,|$)'%(a,'|'.join(PREP)),l,re.I)
        if m:
            r=l[m.end():].strip(' ,'); return b+(' '+r if r and len(r)<60 and PLACE.match(r) and not re.search(r'[⟦:]',r) else '')
    return ''
def tidy(q):
    """a sentence without words for the painter"""
    q=re.sub(r'\b(row|group|family|double) portrait\b',r'\1',q); q=re.sub(r"\b([A-Za-z]) (row) in",r'\1 \2 in',q)
    q=re.sub(r"([^,;:.]*), (?:small,? |tiny,? |small and |tiny and |half )?(?:seen|shown|viewed) (?:only |exactly |straight |small )?(?:from|in) [^,;:.]*, (?=(\w+))",lambda m:m[1]+(' ' if (m[2] in VERB or re.match(r'hands? (a|the|flat|his|her)\b',q[m.end():])) and ', ' not in m[1] else ', '),q)
    q=re.sub(r'\s*\([^)]*\)','',q); q=re.sub(r'^(remembered|imagined|close|outside|indoors|low|from the side|in profile), ','',q,flags=re.I); q=re.sub(r",? from (the|his|her) (character )?sheets?",'',q)
    q=re.sub(r"[,;] (he|she|it|they) (is|are) (seen|shown) from [^;.]*",'',q); q=re.sub(r",? ?\b(all|both|all of them|both of them) (are )?(seen|shown) from [^,;:.]*",'',q); q=re.sub(r",? so (that )?[^,;:.]{0,60}\b(is|are) (seen|shown) (only|just|in profile|from)[^,;:.]*",'',q); q=re.sub(r",? (that|who|which) (is|are) out of focus",'',q); q=re.sub(r",? small and out of focus",', far off',q); q=re.sub(r" and (out of focus|blurred)\b",'',q); q=re.sub(r",? ?(only |just )?[^,;:.⟦]{0,60}\b(is|are) (visible )?in the (picture|frame)\b",'',q); q=re.sub(r",? from the side(?= as\b|[,.;]|$)",'',q)
    q=re.sub(r"\b(is|are) (seen|shown|visible) (only |just )?as ",r'\1 ',q); q=re.sub(r"\b(is|are) (seen|shown|visible) (only |just )?((?:deep |dimly |faintly |small |standing )?(?=(on|in|at|through|under|behind|beside|over|among|between|below|beyond)\b(?! (profile|side view)))|(?=\w+ing\b))",r'\1 \4',q)
    q=re.sub(r",? who (is|are) (seen|shown)( only)? (from|in) [^,;.]*",'',q); q=re.sub(r"\b(is|are) (seen|shown)( exactly| half| only| obliquely)? (from [^,;:.]*? and |small and )(?=[a-z]+s?\b)",'',q); q=re.sub(r"\b(is|are) (seen|shown)( exactly| half| only)? from behind\b",r'\1 turned away from us',q)
    q=re.sub(r",? (and |but )?(so that |of which )?[^,;:.]{0,40}\b(is|are|can be) (not |hardly |never |barely )(to be )?(seen|visible|shown|made out)\b[^,;:.]*",'',q)
    q=re.sub(r",? ?\b(but |and )?(seen |shown |viewed )(\w+ )?(exactly |straight |half |partly |a little |obliquely |slightly |small )*(from|in|at|through|over|across|on|so|as|full|only|against|along) (?:[^,;:.]*? (?:long|high|wide|deep|dark|low|far|steep|clear|small|open|big|broad|great|narrow), )?[^,;:.]*?(?=[,;:.]|$| (stands?|sits?|walks?|kneels?|looks?|rides?|lies?|leads?|comes?|goes?|runs?|climbs?|holds?|moves?|is|are|hurry|hurries|and) )",'',q)
    q=re.sub(r",? (seen|shown) (small|large|close|closely)\b",'',q); q=re.sub(r",? (in profile|out of focus|in close-up|blurred)\b",'',q)
    q=re.sub(r"\bthe foreground\b( of the (picture|scene))?",'the front',re.sub(r"\b(in|In) the (near |left |right |immediate |very )?foreground\b( of the (picture|scene))?",r'\1 front',q)); q=re.sub(r",? ?\b(in|against) (the|a) (far |distant |plain |dark |blurred |dim )*background\b",'',q) if re.search(r'behind',q) else re.sub(r"\bin the (far |distant )?background\b",'behind',q)
    q=re.sub(r",? ?(in|from) (exact |clear |strict )?(side view|profile)( to the (left|right))?,?|,? facing the viewer|,? (away )?from the viewer|,? in the scene\b",'',q,flags=re.I); q=re.sub(r"\b(toward|at|facing) the viewer\b",r'\1 us',q)
    q=re.sub(r",? ?(which |that )?(fills?|filling) (almost |nearly )?(the )?(whole |entire )?(picture|frame|image)( from [^,;.]*)?",'',q)
    q=re.sub(r"\b(outside|out of|beyond) (of )?the (picture|frame|image)( on the (left|right)| to the (left|right))?",'out of sight',q); q=re.sub(r"\bfrom (above|below|behind|beyond) the (picture|frame)",r'from \1',q)
    q=re.sub(r"(\b(edge|side|middle|centre|center|corner|top|bottom|half|part|front|depth)) of the (picture|frame|image)",r'\1',q); q=re.sub(r",? ?\b(in|into|within|across) the (whole )?(picture|frame|image)\b",'',q); q=re.sub(r"\bthe (picture|frame|image)'s (?=edge|left|right)",'the ',q)
    q=re.sub(r",? ?below the (picture|frame)|,? painted (?:in|as|like|with|from|after|entirely)\b[^,;.]*|, (exactly )?(one|two|three|four|five|six|seven|eight|nine|ten|twelve)( of them| in all)?(?=,)|, (quite )?(small|smaller|tiny)(?=,)",'',q); q=re.sub(r", but now (he|she|it|they) ",' now ',q); q=re.sub(r",? ?(there is|and there is|with) (no one|nobody|no figure|nothing)( else)?( anywhere)?\b[^,;:.]*",'',q); q=re.sub(r",? (out of|beyond|above|below|outside) (the )?(frame|picture)\b",'',q); q=re.sub(r" at the (edges?|sides?|corner) of the (picture|frame)",r' at the \1',q); q=re.sub(r", (soft, )?formless (?=[a-z-]* ?(light|radiance))",', soft ',q); q=re.sub(r"\bformless (?=[a-z-]+)",'',q); q=re.sub(r",? in (full |strict |exact |three-quarter |clear )*(side view|profile|view)\b",'',q)
    q=re.sub(r"\b([Ee])xactly (?=[a-z])",lambda m:'',q); q=re.sub(r"\bone single\b,?",'one',q); q=re.sub(r"\bquite (alone|empty|still|bare|dark)\b",r'\1',q)
    out=[]
    for i,g in enumerate(re.split(r'((?:[;:,]) )',q)):
        if i%2: sep=g; continue
        if i and re.match(r"(and |but )?(no|not|without|nobody|never|none|no one|neither|nor|nothing|with no|with nothing|unharmed|unhurt)\b(?! (longer|more than))",g,re.I) and not re.match(r'no one .*(stops|answers|listens)',g): 
            if re.search(r'^not .* but\b',g): out.append(sep+re.sub(r'^not .* but ','',g))
            continue
        if i and sep[0] in ';:' and re.match(r"(only|exactly|just|all|every|the (whole|picture|background|light))\b",g,re.I): continue
        out.append((sep if i else '')+g)
    q=''.join(out); q=re.sub(r"\b(with|and) (no|without)( any)? [^,;:.]*?(?= (between|in|on|at|under|over|past|toward|to|from|and) |[,;:.]|$)",'',q)
    return q
P2='|'.join(PREP)
def smooth(q):
    q=re.sub(r"\b(one|two|three|four|five|six|seven|eight|several|some|many) (other |more |of )?⟦(two|three|four|five|six|seven|eight) (?=[a-z])",r'\1 \2⟦',q,flags=re.I); q=re.sub(r"⟧; (and )?(?=⟦)",r'⟧, \1',q); q=re.sub(r"\bthe ⟦(?=[A-Z]\w+'s? )",'⟦',q)
    """joins the short names into the sentence: a comma that stood after a long description goes"""
    q=re.sub(r"\b(a|an|the|his|her|their|its|this|that|two|three|four|five|six|seven|ten|many|some|several|few|old|young|great|small)((?: [a-z-]+,?){0,3}) ⟦(a|an|the|his|her|their|one|two|some) (?=[a-z])",lambda m:m[1]+m[2]+' ⟦' if all(w.lower() in ADJ or w.lower() in ('vast','huge','single','small','whole','crowded','listening','kneeling','waiting','endless','same','other','other','narrow','great') for w in m[2].replace(',','').split()) else m[0],q,flags=re.I); q=re.sub(r"\b([a-z]+) ⟦\1 ",r'\1 ⟦',q)
    q=re.sub(r"((?:Israelite|people|men|women|children|families|family|fathers|mothers|crowd|slaves)[^;:.⟦]*), ⟦(?:the )?Israelites⟧,?(?= \w)",lambda m:m[1]+(',' if ', ' in m[1] and not re.match(r' (sit|sits|stand|stands|walk|walks|kneel|kneels|look|looks|lie|lies|crowd|come|flee|whisper|dance|sing)\b',q[m.end():]) else ''),q)
    q=re.sub(r"\b(%s|through|with) ⟦(?=(%s|with) )"%(P2,P2),'⟦',q,flags=re.I); q=re.sub(r"\b(two|three|four|five|six|seven|eight|nine|ten|some|several|many) (?:[a-z]+ )?⟦(?=[\w-]+'s? |(his|her|the) )",r'\1 of ⟦',q,flags=re.I)
    q=re.sub(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|some|several|many|few) of ⟦(?!the |his |her |their |one |\w+'s |[^⟧]* of )",r'\1 ⟦',q); q=re.sub(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|some|several|many|few) of ⟦(?!the |his |her |their |one |[\w-]+'s? |people )(?=[^⟧]* of )",r'\1 of the ⟦',q)
    q=re.sub(r"[ ,]*(\b(and|with|in|on|at|of|by|from|between|behind|before|beside|under|against|over|to|into|toward|round|through|along|near|like|above) )?⟦⟧",'',q)
    def f(m):
        a,w,rest=m[1],m[2],m[3]; lw=w.lower()
        if lw in ('and','or'): return a+' '+w+rest if not re.match(r"[^,;:.]*⟦[^⟧]*⟧, (and|or) ",rest) else a+', '+w+rest
        if lw in VERB or lw=='hands' and re.match(r' (a|an|the|flat|his|her|over|out|⟦)',rest) or lw in ('clasps','clasp','tip','tips','breathes','breathe','inhales','peels') or re.match(r"\w+[^s]s$",lw) and lw not in ('his','its','this','as','hands','eyes','arms','lips','always','perhaps','besides','sons','thousands','hundreds','dozens','scores') and re.match(r" (a|an|the|his|her|their|one|two|to|up|out|with|both|and|its|through|only|back|away|straight|slowly|⟦|"+P2+r")",rest) or lw in('slowly','quietly','gently','already','still','also','now','suddenly','just','carefully','silently') and (re.match(r' (\w+)',rest) or [0,''])[1] in VERB: return a+' '+w+rest
        if lw in PREP or lw in('with','that','to','as','toward','of'):
            m2=re.match(r"[^,;:.]*[,;:.]( ?)(\S*)",rest)
            if m2 and (m2[2].lower() in VERB or m2[2].lower() in ('and','has','is')): return a+', '+w+rest
            return a+' '+w+rest
        return a+', '+w+rest
    for _ in range(6):
        n=re.sub(r"(⟧), (\S+)(.*)$",f,q)
        i=0; parts=[]
        # go through every "⟧, word" from left to right
        out=''; s=q
        while True:
            m=re.search(r"⟧, ([\w'-]+)",s)
            if not m: out+=s; break
            r=f(re.match(r"(⟧), ([\w'-]+)(.*)$",s[m.start():],re.S)); g=re.split(r'[;:.]',out+s[:m.start()+1])[-1].split(', ',1)
            if re.search(r"⟦(\w+ing|his|her|their) [^⟧]*⟧$",out+s[:m.start()+1]): r='⟧, '+r.lstrip('⟧, ')
            if len(g)>1 and m[1].lower() in VERB and not re.search(r'⟦[A-Z][^⟧]*⟧$',g[1]) and not verbs('X '+g[1]) and re.match(r"(seated|now|still|already|his|her|with|in|on|bent|dressed|wrapped|alone|\w+ing|\w+ed)\b",g[1]): r='⟧, '+r.lstrip('⟧, ')
            k=len(m[0])-(0 if r.startswith('⟧, ') else 1); out+=s[:m.start()]+r[:k]; s=r[k:]
        q=out; break
    return q
def clean(q):
    q=re.sub(r'[⟦⟧]','',q); q=re.sub(r'\s+',' ',q); q=re.sub(r", (seen|both|all)(?=[,;.]|$)",'',q); q=re.sub(r"^([^,;:]*), (?=(\w+) )",lambda m:m[1]+' ' if (m[2] in VERB-AMB or m[2] in VERB and not verbs(q[m.end():])) and not verbs(m[1]) and not re.search(r'\b(who|which|that|where)\b',m[1]) else m[0],q); q=re.sub(r"^([^,;:]*), ((?:with|in|on|under) [^,;:]*?) (?=(\w+)\b)",lambda m:m[1]+' '+m[2]+' ' if m[3] in VERB-AMB and not verbs(m[2]) and not verbs(m[1]) and re.search(r'^[A-Z]',m[1]) and not re.search(r'\b(who|which|that|where)\b',m[2]) else m[0],q); q=re.sub(r"\b(in|on|from|through|to) which, ",r'\1 which ',q); q=re.sub(r"\bat the (left|right|top|bottom) of the picture",r'on the \1',q); q=re.sub(r"\b(just )?outside the (left|right) of the picture",'out of sight',q); q=re.sub(r",? as in the attached sheet",'',q); q=re.sub(r"\b(of|in|on) the (picture|frame|scene)\b(?= *[,.;]|$)",'',q); q=re.sub(r"(^|, |: |\b(?:with|in) )(an? )?(very |medium )*(close|wide|low|high)[ -](upward |ground-level )?(view|shot)( low| from [^,:.]*?)?( to the ground| at ground level| of|,)? ?",r'\1',q,flags=re.I); q=re.sub(r"\b([\w-]+), (?:[A-Z][\w-]+|the|bearded) \1(?=[,;.]| (?:stand|sit|look))",r'\1',q); q=re.sub(r"\b(\w+) of \1 of\b",r'\1 of',q); q=re.sub(r"\ba few a\b",'a',q); q=re.sub(r",? and a little (to one side|from the side|to the side|above)\b",'',q); q=re.sub(r"\bthe viewer\b",'us',q); q=re.sub(r",? ?(and )?(which |that )?(fills?|filling) (almost |half )?the (whole |entire |dark )?(background|picture|frame)\b( completely| from [^,;.]*)?(?=[,;.]|$)",lambda m:' fills everything behind' if m[3]=='fills' and not m[2] and not m[1] else '',q); q=re.sub(r"\bThe whole picture is (filled by )?",lambda m:'Everything is ' if not m[1] else '',q); q=re.sub(r"\b(in|from) the (dark |wide |far )?foreground\b",r'\1 front',q)
    q=re.sub(r"(^|, |: |; |\b(?:by day|by night|at night|at dusk|at dawn) )(an? )?((?:very|medium|painted|map-like|broad|wide|quiet|far|half|close|high|low)[ -])+view\b( from [^,:;.]*?)?( of| over|,|:)? ?",r'\1',q,flags=re.I); q=re.sub(r"\b(two|three|four|opposite|far) (sides|edges|corners) of the (picture|frame)",r'\1 \2',q)
    q=re.sub(r"\b([Mm])en of (men|people) of",lambda m:('P' if m[1]=='M' else 'p')+'eople of',q); q=re.sub(r' ([,.;:])',r'\1',q); q=re.sub(r'([,;:])(?=[,;:.])','',q); q=re.sub(r'^[\s,;:]+|[\s,;:]+$','',q); q=re.sub(r'\b(\w+) \1\b(?! \1)',lambda m:m[0] if m[1].lower() in('had','that') else m[1],q)
    q=re.sub(r"\ba (?=[aeio][a-z]|un[a-z]|hour)(?!one\b|once\b|uni|eu)",'a',q); q=re.sub(r"\ba (?=(?:old|empty|open|army|arm|angel|altar|ancient|enormous|immense|iron|ivory|earthen|elder|elderly|Israelite|Egyptian|Assyrian|Ammonite|Aramean|unhewn|uneven|olive|orange|ochre|oil|oak|ox|upright|upper)\b)",'an ',q); q=re.sub(r"\ban (?=(?:great|big|small|young|long|low|high|wide|plain|bearded|Roman|dark|round|grey|white|tall|broad)\b)",'a ',q)
    q=re.sub(r"^(his|her|their) (?=(neighbou?r|servant|spokesman|shield bearer|wife|husband|father|son|firstborn son|small daughter|grown daughter)\b)",'a ',q,flags=re.I)
    return cap(q.strip())+('' if re.search(r'[.!?]$',q) else '.') if q else ''
BODY={'eyes':'are','brows':'are','lips':'are','hands':'are','arms':'are','shoulders':'are','fingers':'are','face':'is','head':'is','mouth':'is','gaze':'is','beard':'is','brow':'is','hair':'is','jaw':'is','forehead':'is','cheeks':'are'}
def whole(q):
    """"Eli, pleading, his eyes full of sorrow" becomes "Eli is pleading, his eyes full of sorrow" """
    m=re.match(r"^([^,;:]{2,60}?),? (?:(?:now|still|already|just|\w+ly) )?(\w+ing) (.+)$",q,re.S)
    if m and not verbs(m[1]) and len(m[1].split())<9 and not re.search(r" (with|and|on|under) ",m[1].replace(' and ⟦','')) and not PLACE.match(q) and not re.search(r'\b(who|which|that|where|while|when)\b',m[1]) and m[1].split()[-1].lower() not in DET and (m[1].split()[-1].lower() not in ADJ or m[1].endswith('⟧')) and m[2].lower() not in ('flowering','towering','morning','evening','king','ring','wing','string','spring','nothing','something','everything','during','clothing','building','painting','ceiling','offering','opening','lightning','wedding') and re.match(r"(a|an|the|his|her|their|its|two|out|both|one|\w+ly|up|down|away|back|side|together|still|alone|and|to|"+'|'.join(PREP)+r")\b|⟦",m[3]) and not any((x.split() or [''])[0] in VERB or re.match(r'and (\w+)',x) and re.match(r'and (\w+)',x)[1] in VERB and not re.match(r'and (\w+)',x)[1].endswith('ing') for x in re.split(r'[,;] ',m[3])[1:]) and not (re.search(r' ([a-z]+s) (?=(his|her|their|a|an|the|at|on|in|to|up|down)\b)',m[3].split(',')[0]) and re.search(r' ([a-z]+s) (?=(his|her|their|a|an|the|at|on|in|to|up|down)\b)',m[3].split(',')[0])[1] in VERB-AMB):
        a=m[1]; return a+(' are ' if plural(a) else ' is ')+q[len(a):].lstrip(' ,')
    if verbs(q.split(', who ')[0].split(' while ')[0]): return q
    m=re.match(r"^([^,;:]{2,90}), (.+)$",q,re.S)
    if not m or PLACE.match(q): return q
    a,b=m[1],m[2]; l=a.split()[-1].lower()
    if re.match(r"(An?|The) [a-z]+$",a) and re.search(r"(ed|ing|en|ge|le|ous|ful|ant|ent|y)$",a): return q
    if (l in ADJ or l.split('-')[-1] in ADJ) and not a.endswith('⟧'): return q
    be='are' if plural(a) else 'is'; w=re.match(r"[\w'-]+",b); w=w[0].lower() if w else ''
    x=re.match(r"(his|her|its|their) ((?:[\w-]+,? ){0,4}?)("+'|'.join(BODY)+r") (?!(and|shawl|scarf|cloth|covering|band|veil|wrap)\b)(.+)$",b,re.S)
    if x: a=re.sub(r"(⟧) (by|in|on|at|with|from|under|before|behind|outdoors|indoors|against|above)\b.*$",r'\1',a)
    if x: a=re.sub(r"^(The|A) (\w+ )?face of (?=⟦)",'',a)
    if x and len(a.split())<8 and not re.match(r'(of|in the|which|who|that)\b',x[5]): return a+("'" if a.rstrip('⟧').endswith('s') and be=='are' else "'s")+' '+x[2]+x[3]+' '+BODY[x[3]]+' '+x[5]
    if re.match(r"(one|both|a|two) ([\w-]+ )?(hands?|arms?|fingers?|fists?)\b",b): return a+(' have ' if be=='are' else ' has ')+b
    if re.match(r'(side by side|close together|face to face|hand in hand|arm in arm|in (tears|despair|prayer|mourning|chains|shock|armor|armour)|on (his|her|their) knees|at prayer|full of)\b',b): return f'{a} {be} {b}'
    if w=='who': return a+' '+b[4:] if not re.search(r", (\w+)",b) or re.search(r", (\w+)",b)[1] not in VERB else q
    if w=='as':
        y=re.match(r"as (he|she|it|they) (.+)$",b,re.S)
        if y: return a+' '+y[2]
    y=re.match(r"((?:\w+ly |half |still |just |now |quite )?)([\w-]+)(.*)$",b,re.S)
    if y:
        v=y[2].lower()
        if not v.endswith('ing') and not re.match(r"(,| (and|with|in|on|at|from|of|by|as|but|to|after|under|against|before|beside|for|now|again)\b|[.;]|$)",y[3]): return q
        if v.endswith('ing') and v not in('flowering','towering','morning','evening','king','ring','wing','string') or v in ADJ or re.search(r'(ed|ful|ous|less|ive|ent|ant|ary|awn|orn|oken|ung|ost)$',v) or v in ('alone','asleep','awake','afraid','weary','angry','uncertain','glad','sad','sorry','uneasy','drunk','firm','earnest','alert','lit','lost','sure','certain','intent','tense','humble','joyful','sober','cold','hard','near','thoughtful','bitter','ashamed','breathless','moved','close','deep','happy','unhappy','troubled'): return f'{a} {be} {b}'
    return q
CUT=r"(?=(?:while|who|whose|his|her|its|their|as|so|where|with|which|one|the other|others|from|in|on|under|behind|beside|before|above|below|against|like|over|at|both|each|and (?:his|her|the|a|an|behind|beside|before|above|on|in|far|over|under|two|one|some|others|round)|[a-z]+ing)\b)"
LOOK=r"\b(skin|hair|beards?|tunics?|robes?|mantles?|dress|dresses|shawls?|cloaks?|kilts?|headcloths?|head cloths?|head scar(f|ves)|turbans?|sash|belts?|sandals|braids?|face|nose|brows|eyes|bareheaded|clean-shaven|wool|linen|border|forehead|jaw|cap|temples|build)\b"
def bare(q):
    """a long sentence without what people wear and how they look"""
    c=q.split(', '); out=[re.sub(r" (with|in|of about) [^;:]*$",'',c[0]) if re.search(LOOK,c[0]) and re.search(r" (with|in) [^;:]*"+LOOK,c[0]) and not verbs(c[0]) else re.sub(r" of about [\w-]+",'',c[0])]
    for x in c[1:]:
        if out[-1].split()[-1:] and out[-1].split()[-1].lower() in ADJ and x.split()[0].lower() not in ('in','with','a','an','his','her','and'): out.append(x); continue
        if re.search(LOOK,x) and not verbs('X '+x) and ';' not in x and len(x)<110 and not re.search(r"\w+ing\b",x.split(' ')[0]): continue
        if len(out)>0 and len(x.split())<4 and not verbs('X '+x) and x.split()[-1].lower() in ADJ and x.split()[0].lower() not in ('a','an','the') and len(c)>4 and re.search(LOOK,q): continue
        if re.search(LOOK,x) and ' who ' in x and re.match(r"(in|with) ",x): x='who '+x.split(' who ',1)[1]
        if re.search(LOOK,x):
            m=re.match(r"(in|with|and) (an? |the )?[^;:]*?"+LOOK+r"( of [\w-]+)? (?=(\w+)\b)",x)
            if m and x[m.end():].split()[0] in VERB: x=x[m.end():]; out[-1]+=' '+x; continue
        out.append(x)
    q=', '.join(out); return re.sub(r"^([^,]*), (\w+)(?= )",lambda m:m[1]+' '+m[2] if m[2] in VERB else m[0],q)
def fit(q,n=MAX):
    """the longest beginning of the sentence that is whole and not longer than n"""
    if len(q)>n and verbs(q): q=bare(q)
    if len(q)<=n: return q
    best=''; loose=''
    for m in re.finditer(r"[;:] |, "+CUT+r"| (?=(?:while|as|where) )|, (?=and )| (?=and (\w+) )| (?=(?:that|which|with|from|under|toward|beside|behind|so that) )",q):
        h=q[:m.start()]; rest=q[m.end():]; k=q[m.start()]
        if len(h)>n-1: break
        l=re.split(r'[,;:] ',h)[-1].split(); e=l[-1].lower()
        if len(h)<35 or k==':' and not verbs(h) or e in PREP or e in ('a','an','the','his','her','their','its','and','with','of','to','as','is','are') or h.count('“')!=h.count('”'): continue
        if verbs(q) and not verbs(h) and not (k==';' or re.match(r'(while|who|whose|where|which|as)\b',rest)): continue
        if m[1] and m[1] not in VERB: continue
        if k==',' and re.search(r'\b(who|whose|which|that|where)\b[^,]*$',h) and not verbs(re.split(r'\b(who|whose|which|that|where)\b',h)[0]) and verbs(rest): continue
        if k==',' and re.search(r", (on|in|at|from|under|with|before|behind|beside) [^,]*$",h) and not verbs(re.sub(r", (on|in|at|from|under|with|before|behind|beside) [^,]*$",'',h)): continue
        if re.match(r'^(while|as|when|where)\b',h,re.I) and h.count(',')<1: continue
        if k==' ' and not re.match(r'while\b',rest):
            if e not in ADJ and len(h)>70: loose=h
        elif e not in ADJ or k in ';:' or re.search(r'\b(is|are|his|her|their|its) [^,]*$',h): best=h
    best=best if len(best)>60 or not loose else loose
    return best+'.' if best else ''
def known(x,full):
    """a place that stands alone in the text gets a few more words than its name"""
    b=full.get(x.split(',')[0]) or full.get(x)
    if not b or len(x.split())>5: return x
    m=re.match(r"^([^,:;]+)[,:] (.+)$",re.split(r'[;.(]',b)[0])
    if not m or NEG.match(m[2]): return x
    t=m[2]; h=short(t) if re.match(r'(an?|the|one|some|low|small|two|many) ',t) else ''
    h2=re.sub(r"[;:].*$",'',t); h=h2 if len(h2)<120 and re.match(r'(an?|the|one) ',h2) and not re.search(r'\bno\b',h2) and h2.split()[-1].lower() not in ADJ else h
    return x+(', '+h if len(h.split())>2 else '')
SHE=re.compile(r"\b(woman|girl|mother|daughter|wife|queen|widow|sister|Bilhah|Mary|Martha|Rachel|Leah|Rebekah|Sarah|Sarai|Hagar|Ruth|Naomi|Hannah|Esther|Abigail|Michal|Bathsheba|Tamar|Delilah|Jezebel|Deborah|Miriam|Elizabeth|Eve|Rahab|Anna|Lydia|Rhoda|Dinah|Zilpah|Jael|Orpah|Gomer|Judith|Hulda|Huldah|Vashti|Priscilla|Sapphira|Salome|Herodias)\b")
FINITE='|'.join(sorted({v for v in VERB-AMB if len(v)>2}|set('is are has have stand stands sit sits walk walks lie lies look looks hold holds run runs hang hangs kneel kneels lean leans come comes go goes rise rises opens peep peeps wait waits watch watches rests works leads climbs climb'.split())))
def comma(a):
    """"four men of Gerar, stand in a doorway": one lone comma between subject and verb goes"""
    def f(m):
        x=m[2]; before=a[:m.start()]+m[1]
        if verbs(x+' ') or re.search(r"\b(who|which|that|whose|where)\b",x) or re.search(r", (and|but|while|as) $",m[1]) and not verbs(re.split(r"[.;:] ",before)[-1]): return m[0]
        return m[1]+x+' '+m[3]
    a=re.sub(r"\b([\w-]+), (?=([\w-]+) )",lambda m:m[1]+'\x01 ' if m[1].lower() in ADJ-{'light'} and m[2].lower() in ADJ else m[0],a)
    return re.sub(r"(^|[;:.] |, (?:and|but|while|where|as) |(?<!,) while )([^,;:.]{3,110}), ("+FINITE+r")\b(?= |[.;,])",f,a).replace('\x01',',')
NOTING=set('evening morning king during facing ceiling offering building ring spring being sling wing string clothing wedding covering dwelling landing crossing opening clearing railing gathering nothing something anything everything according thing burning living flying running sleeping rolling flowing dying standing longing meaning feeling learning warning understanding rejoicing beginning'.split())
LIE=re.compile(r"\b(land|lands|plain|plains|valley|valleys|lake|city|cities|town|towns|village|villages|sea|ocean|field|fields|desert|country|river|road|path|street|streets|island|islands|sky|light|night|dawn|dusk|darkness|shadow|camp|court|square|ruins?|heap|heaps|scrolls?|stones?|rock|graves?|pool|wasteland|waste|garden|vineyard|vineyards|coast|shore|beach|marsh|steppe|wilderness|floor|table|hills?|Jerusalem|Babylon|Nineveh|Samaria|Rome|Bethlehem|Nazareth|daylight|sunlight|sunrise|sunset|evening|morning|snow|fog|mist)$",re.I)
STAND=re.compile(r"\b(mountains?|towers?|houses?|temple|altars?|trees?|palace|walls?|gates?|building|buildings|gateway|tents?|pillars?|columns?|throne|jars?|cedars?|oaks?|palms?|men|man|woman|women|boy|girl|people|soldiers?|crowd|elders|priests?|servants?|king|queen|sheep|goats?|oxen|donkeys?|camels?|horses?|flock|flocks|herd|herds)$",re.I)
CLOTH=r"(?:cloak|robes?|tunics?|mantles?|dress|dresses|shawl|scarf|linen|wool|armou?r|clothes|garments?|kilts?|sleeves?|white|sackcloth|headcloth|turban|purple|cloth|skins?|green|brown|grey|blue|red)"
MORE=set('melt melts tips bakes crash crashes race races marches halt halts gnaws gnaw bursts clasp clasps runs lies walks hands falls stand holds swim swims mirrors rests lie reflects fit picks walk slinks grows tear rolls pack knocks flows forces flash wheels finish cover overrun lead welcomes pays find leads serves chooses cuts licks drops jumps unfold disappear scratches leaves braces rears circle lunges strengthens lolls cups shouts talks smooth winds vanish snap drives plunge prowl set hew press complains feeds lounges strain lower turns hold dry stick stray skip finds chases weave pick thunder shape shapes separate plunge plunges wells well thunders lap laps unties untie wrenches wrench reports report bends protests protest talk rests jump jumps greet greets pat pats swallow swallows warm warms harness harnesses embrace nibble tie untie gasps bows reap reaps pluck plucks clasps sow sows graze water waters fords curl curls flutter flutters hop hops sweeps glides glide drift drifts lean leans rise rises burns takes laughs lay lays share shares walk drink drinks eat eats dance dances sleeps sleep crosses work works seethes boils ride rides carry pour drag haul pull push build sit wait waits look looks loses lose sinks sets leap leaps soar soars cling spill spills open opens blow blows dissolve dissolves strides teems sprouts keep keeps pray prays plough ploughs bow bows'.split())
NOUNY=set('light face faces empty close glow rise smile lean tower shoulder wind stream crowd shields spread work bow heap shield fold hide hides dance flood cut plants plant question sweat block blocks rows row stretch scatter place lower hammer camp swarms swarm pile split storm waves bows folds plough leaves march open rest stop answer lead sleep row'.split())
def finite(q):
    """does the main clause have a verb? what stands after "as", "who", "which"... doesn't count"""
    q=re.split(r"[;:] ",q)[0]; isv=lambda x:x.lower() in VERB or x.lower() in MORE or x.endswith('ed')
    def sub(m): # drops the subordinate clause up to its own verb
        w=m[0].split(' '); i=next((i for i,x in enumerate(w) if i and isv(x)),len(w)); return ' '.join(w[i+1:])
    q=q.replace(' in the days of the kings','').replace(' called up as soldiers','').replace(' fighting as soldiers','')
    if re.search(r" (face each|walks away|tumble down|strolls along|share bread|faces [A-Z])\b",q): return True
    q=re.sub(r"\b(?:who|whom|whose|which|that|where|while|as if|as though|as|than|so that|when)\b[^,.]*",sub,q)
    if re.search(r"\b(lies|stands|sits|walks|hangs|sticks|kneels|holds|lie|sit|stand|open|opens) (on|in|at|under|beside|out|before|up|side|one|two|a|the|\w+ly)\b",q): return True
    q=re.sub(r"\b(eyes|hands|hand|mouth|arms|lips|jaws|door|flap|gate|doors|gates) (half |wide )?(open|shut|closed)\b",r'\1',q)
    w=re.findall(r"[A-Za-z'-]+|,",q); low=[x.lower() for x in w]
    k=lambda i:low[i+1] if i+1<len(low) else ''
    pl=lambda i:any(re.search(r"(?<![s'])s$|(?:men|people|children|sheep|and)$",x) for x in low[:i]) and low[i-1] not in DET and low[i-1] not in ADJ and low[i-1] not in PREP
    if any(i and (x in NOUNY or x in MORE) and not x.endswith('s') and x not in ('light','face','close','empty','open','glow','sweat') and pl(i) and k(i) not in ('',',','of','and','to','with') and low[i-1] not in ('and','or','of','with') for i,x in enumerate(w)): return True
    return any(x in VERB and i and (x not in AMB or low[i-1] not in DET and low[i-1] not in ADJ and low[i-1] not in PREP) and (x not in NOUNY or k(i) in ('a','an','the','his','her','their','one','two','up','down','out','away','toward','together','past','close','him','them','it','side','before','round','at','on','in','inside') and not (x in ('light','face','faces','glow','sweat','empty','smile','tower','shoulder','shields','hides','plants','blocks','leaves','bows','bow') and k(i) in ('on','in','at','before','round','inside','side')) or x in ('stand','rest','lead','stop','work','lean','sleep') and (k(i).endswith('ly') or k(i) in PREP)) for i,x in enumerate(w)) or any(x in MORE and 0<i<len(w)-1 and low[i-1] not in DET and low[i-1] not in ADJ and low[i-1] not in PREP+['of','with','last','s'] and "'s" not in w[i-1] and (low[i+1] in DET or low[i+1] in PREP or low[i+1] in ('up','down','away','out','back','to','him','them','alone','side','together','round') or low[i+1].endswith('ly')) for i,x in enumerate(w)) or bool(re.search(r"\b(finally|at last|slowly|softly|silently|gently|still) \w+s\b",q))
def full(a):
    """a line without a verb gets one: "Moses, singing" -> "Moses is singing", "a city on a hill" -> "a city lies on a hill" """
    m=re.match(r"(.*?[.!?])( [A-Z].*)?$",a,re.S); q,rest=(m[1],m[2] or '') if m else (a,'')
    if finite(q) or len(q.split())<4: return a
    m=re.match(r"([^,;:]{3,110}) (?:who|that) (\w+)\b(.*)$",q,re.S) # "a man in a white tunic who blows a horn"
    if m and (m[2] in VERB or m[2] in MORE) and not re.search(r"\b(who|as|that|which)\b",m[1]): return m[1]+' '+m[2]+m[3]+rest
    m=re.match(r"((?:(?:At|In|On|Inside|By|Before|Behind|Outside|Under|Beside|From|Out|Near|High|Far|Below|Above|Between|Through|Along|Across|Over|Round|Around|Beyond|Late|Early|Deep)\b[^,;:]{3,90}), |(?:At|By|Before) (?:night|day|dusk|dawn|noon|sunrise|sunset|midday|daybreak|evening|lamplight|moonlight|torchlight) |In (?:the )?(?:\w+ )?(?:morning|evening|night|daylight|moonlight|lamplight|light) )(?=(?:an?|the|one|two|three|four|five|six|seven|many|some|several|his|her|[A-Z]\w+)\b)(.*)$",a,re.S)
    if m:
        c=m[2][:1].isupper(); x=full(cap(m[2])); return m[1]+(x if c else x[:1].lower()+x[1:])
    adj=lambda w:w.lower() in ADJ or bool(re.search(r"-(?:\w+(?:ed|en)|red|blue|green|brown|grey|white|black|gold|old|high|shaven|off)$",w))
    many=lambda n:not re.match(r'(The|An?) \w+ who ',n) and (plural(re.sub(r"([\w-]+) and (?=([\w-]+) )",lambda m:'' if adj(m[1]) and adj(m[2]) else m[0],n)) or bool(re.match(r"(?:Seas|Strips|Terraces)\b|[A-Z][\w ]+, [A-Z]\w+ and [A-Z]\w+,|An? [^,]*, an? [^,]* and an? [^,]*,",q)) or bool(re.match(r"(?!Moses|Jesus|James|\w+(?:us|as|is|ss)\b)[A-Z]\w+s$|Deer$|.* and (?:beside|behind) (?:him|her) ",n)))
    B=lambda n:('are' if many(n) else 'is'); S=lambda v,n:v if many(n) else v+'s'
    prep=r"(?:on|at|under|among|beside|before|between|behind|beyond|near|high (?:above|over|on|up|in)|far (?:off|away|out|below|above)|inside|above|over|along|across|beneath|amid|side by side|out of doors|outdoors|face to face|half (?:in|hidden|asleep|turned|buried|open)|against|around|deep in|alone|outside)"
    adv=r"(?:"+P2+r"|with|his|her|their|its|a|an|the|to|up|down|out|back|away|and|together|\w+ly|straight|hard|aside|round|as|two|one|for|both|toward|like|someone|something|about|alone|still|side|close|quite|at|fast)"
    part=r"(?:\w+ing(?= "+adv+r"\b|[,.])|(?:(?!shed|need|seed|reed|weed|feed|speed|crossbred|hundred|bleed|breed)\w{2,}ed|laden|overgrown|woven|blown|strewn|sunk|bent|torn|held|spread|worn|hung|laid|bound|lit|bowed|frozen|fallen|drawn|carved|hidden|broken)(?= (?:"+P2+r"|together|with|by|to|tight|and|as|open|down|low|wide|round|half|out|up|side|high|alone|shut)\b)|(?<=, )\w+ing(?= \w))"
    m=re.match(r"^((?:On|In|At|To|High|Far|Below|Above|Behind|Before|Beside)\b(?: the (?:far )?(?:left|right|middle|centre|distance|background)| front| it| him| them)(?: (?:of|on|in) [^,;]{3,40}?)?,?) (?=(an?|the|one|two|three|four|five|six|many|some|[A-Z]\w+)\b)(.*)$",q)
    if m:
        n=re.split(r",| and (?:on|beside|behind|before|round|over|above|in) | (?:with|in|on|of|at|beside) ",m[3])[0]; return m[1].rstrip(',')+' '+B(n[:1].upper()+n[1:])+' '+m[3]+rest
    m=re.match(r"([^:;,]{5,80}): ([A-Z][^:;]*)$",q) # "the hall of Saul's house: David, speaking"
    if m and re.match(r"(The|An?) [^:]*\b(hall|room|court|courtyard|street|camp|tent|house|gate|square|palace|cave)\b",m[1]) and not re.match(r"(An?|The|One) \w+ (?!man|woman)",m[2]): return 'In '+m[1][:1].lower()+m[1][1:]+', '+full(m[2])+rest
    if PLACE.match(q) or re.search(r"\blight (?:runs|falls|rests|streams)\b",q) or re.match(r"(Very|First (?!light over|light on)|Then|Now|Only|Again|Late|Early) ",q): return a
    hold=lambda m:m[0].replace(' ','\x02').replace(',','\x01'); un=lambda x:x.replace('\x01',',').replace('\x02',' ')
    t=re.sub(r"\b([\w-]+), (?=([\w-]+) )",lambda m:m[1]+'\x01 ' if adj(m[1]) and adj(m[2]) else m[0],q)
    t=re.sub(r"^((?:An?|The|One|Two|Three|Many) \w+), (?=(?!an?\b|the\b|his\b|her\b|its\b|their\b|one\b|two\b|both\b|in\b|on\b|at\b|with\b|now\b|very\b|half\b|still\b|all\b|each\b|\w+ing\b)\w+ \w+)",'\\1\x01 ',t)
    t=re.sub(r"(?<=[A-Za-z]) in (?:late |early |high )?(?:spring|summer|autumn|winter)\b",hold,t)
    t=re.sub(r"(?<=[A-Za-z]) (?:in the (?:days|time) of (?:the |King )?\w+|at (?:[A-Z]\w+|night|evening|dusk|dawn|noon|sunset|sunrise|midday)|in (?:the )?(?:[\w-]+,? ){0,5}sleeves?(?: of (?:[\w-]+,? ){0,3}(?:wool|linen))?)",hold,t)
    h=re.match(r"^((?:(?!, |; |: )[^.])*?)(?=,? "+prep+r"\b|, |; |: | (?:in|with|by|from|without|full)\b| "+part+r"|\.)",t)
    if not h or not h[1] or adj(re.split(r'[ \x01\x02]+',h[1])[-1]) or h[1].lower() in DET: return a
    n=un(h[1]); x=t[h.end():]; core=re.split(r" of ",n)[0]
    def put(i,w):
        b=t[:i].rstrip(' ,'); return un(b+(',' if ', ' in b and t[:i].rstrip().endswith(',') else '')+' '+w+' '+t[i:].lstrip(' ,'))+rest
    if re.match(r", (?:an?) ",x) and not many(n) and re.match(r"^(?:King |Mount |The )?[A-Z]\w+(?: [A-Z]\w+)*$",n) and not re.match(r"(Night|Evening|Dusk|Dawn|Sunset|Sunrise|Morning|Noon)$",n) and not re.search(r", "+part,x): return un(t[:h.end()]+' is'+x[1:])+rest
    if re.match(r",? "+prep+r"\b",x) and not re.match(r", (?:above|below|behind|beside|over|under|before|high|far|round|inside|outside) (?:the|a|an|one)\b",x) and not re.match(r",? \w+ (?:it|him|her|them)\b",x):
        c=x.lstrip(', ').split()[0]; v=B(n) if c in('side','half','out','outdoors','face','alone','deep') or re.match(r"on (?:his|her|their) ",x.lstrip(', ')) else S('fall',n) if core.lower().endswith('rain') else S('lie',n) if LIE.search(core) else S('stand',n) if STAND.search(core) else B(n)
        return put(h.end(),v)
    for m in re.compile(r"(?:(?<=, )|(?<=\w ))"+part).finditer(t,h.end()):
        i=m.start(); w=m[0].lower(); pre=t[:i].rstrip(); last=re.split(r"[ ,]+",pre.rstrip(' ,'))[-1].lower() if pre else ''; seg=re.split(r"[,;:] ",pre+(' ' if pre.endswith(',') else ''))[-1]
        if w.endswith('ing') and not re.match(r' '+adv+r"\b|[,.]",t[m.end():]) and (adj(last.strip(',')) or last.strip(',').endswith('ed') or not re.search(r"\b(man|woman|men|women|boy|girl|hands?|family|people|children|priests?|servants?|soldiers?|king|queen|crowd)\b|^[A-Z]\w+$",core)): continue
        if w in NOTING or re.search(r"[;:]",pre): continue
        if not pre.endswith(','):
            if re.match(r"(sitting|resting|standing|laying|lying|leaning|drinking|eating|clinging)$",w) and not re.match(r"\S+ \w+ (it|him|her|them)\b",t[i:]) and re.search(r"^[^,]* with ",pre+' '): return put(i,B(n))
            if ',' in pre or re.search(r"(ly|ble|ful|ous|ss)$",last): continue
            if last in ADJ or last in DET or last in PREP or last in ('of','with','and','or','the','very') or re.search(r"\b(his|her|their|its|one|both|with|while|who|which|that|where|and|dust|tears)\b",seg) and not (re.search(r"\bhands?\b",n)): continue
        return put(i,B(n))
    m=re.match(r"(?:(?! his | her | their | one | both )[^;:])*?, (?=(his|her|their|both|one)\b (?:\w+ ){0,3}?(?:eyes|face|head|hands?|arms?|jaw|chin|fists?|lips|fingers?|brows?|eyebrows?|mouth|shoulders|cheeks)\b)",t[h.end():])
    if m: return put(h.end()+m.end(),'have' if many(n) else 'has')
    m=re.match(r" (in|with|without|by|from|full)\b",x)
    if m and re.match(r" with (?:its|their) ",x) and (LIE.search(core) or STAND.search(core)): return put(h.end(),S('lie',n) if LIE.search(core) else S('stand',n))
    if m and m[1]=='with' and not re.search(r"\b(old|young|about)\b",n): return un(t[:h.end()]+' '+('have' if many(n) else 'has')+t[h.end()+5:])+rest
    if m and m[1]=='in': return put(h.end(),B(n) if re.match(r" in (?:[\w-]+,? ){0,6}"+CLOTH+r"\b",x) else S('lie',n) if LIE.search(core) else S('stand',n) if STAND.search(core) else B(n))
    m=re.match(r", (?:very |quite |now |still |almost |half )?(\w+)(?=[,.]| and | with | in | at | on | far | under | like )",x)
    if m and (m[1].lower() in ADJ or m[1] in('full','ready','moved','stricken','ashamed','alone','silent','empty','awake','asleep')) : return put(h.end(),B(n))
    if re.match(r", like ",x): return put(h.end(),B(n))
    if '\x02' in h[1] and re.match(r"[,:;]",x): # "a mountain valley at evening: a spring"
        i=h[1].index('\x02'); c=h[1][:i]; return un(c+' '+(S('lie',c) if LIE.search(c) else S('stand',c) if STAND.search(c) else B(c))+t[i:])+rest
    m=re.match(r"([^;:]{3,130}), who (\w+)\b(.*)$",q,re.S)
    if m and m[2] in VERB and not re.search(r"\b(who|as|that|which|while)\b",m[1]): return m[1]+(', ' if ',' in m[1] else ' ')+m[2]+m[3]+rest
    return a
def mend0(a):
    """a face doesn't speak, and hands don't "come from sleeves": the person or the hands do the thing"""
    a=comma(re.sub(r'\b(Israelite|Egyptian|Philistine|Assyrian|Babylonian|Midianite|Roman|Moabite|Ammonite)s (?=(men|women|captives|soldiers|people|children|slaves|warriors|elders|families|leaders|prisoners|workmen|fathers|mothers)\b)',r'\1 ',a)); a=re.sub(r'\b(?:in the middle of|in) inside\b','inside',a); a=re.sub(r'^In inside\b','Inside',a); a=re.sub(r'(?<!\.)\.\.(?!\.)','.',a)
    a=re.sub(r'\b(?:from )?the (?:chest|waist) up (?:of )?','',a); a=re.sub(r"\b(soft|long|far|very|small|deep), \1\b",r'\1',a)
    m=re.search(r": ([^:;,.]{3,30})\.$",a) # "...toward a city close ahead: a walled city."
    if m and (len(m[1].split())<2 or m[1].split()[-1].lower() in a[:m.start()].lower() or re.search(r"'s? (men|camp)$",m[1])): a=a[:m.start()]+'.'
    a=re.sub(r"^The (?:face|head) of (?=[^,;.]{2,50}'s (?:weary |lifted )?(?:eyes|face|head) )",'',a)
    a=re.sub(r"^([^,;.]{2,50} (?:hands|hand)) (?:is|are) coming from ((?:(?!, \w+ing )[^;.])*), (\w+ing)\b",lambda m:f"{m[1]}, in {m[2]}, {'are' if m[1].endswith('s') else 'is'} {m[3]}",a)
    a=re.sub(r"^([^,;.]{2,50} hands?) (?:is|are) coming from ([^,;]*?) (hold|holds|draw|draws|lie|lies|let|lets|knot|knots|tie|ties|lay|lays|press|presses|pull|pulls|open|opens|take|takes|cut|cuts|pour|pours|break|breaks|rest|rests|lift|lifts|set|sets|work|fold|folds|give|gives)\b",r'\1, in \2, \3',a)
    m=re.match(r"^([^,;.]{2,60}?)['’]s (?:\w+ )?(?:head|eyes|face|lips|brow|cheeks) (?:is|are) ",a); n=m and re.compile(r", (?=(?!shining|burning|running|kneeling|trembling|according|during|evening|morning)[a-z]+ing\b)").search(a,m.end())
    if n and not re.search(r"\b(his|her)\b|;",a[m.end():n.start()]): a=a[:n.start()]+('; she is ' if SHE.search(m[1]) else '; he is ')+a[n.end():]
    x=full(a.replace(' aangry ',' an angry ')); a=x if len(x)<=MAX else a
    a=re.sub(r"\b(one|two|three|four|five|six|some|several|many|oldest|youngest|[OTFS]\w+) of (?=(?:elders|rulers|scribes|leaders|priests|princes|disciples)\b)",r'\1 of the ',a); a=re.sub(r"\bof the a group\b",'of a group',a)
    a=re.sub(r"\b(to|by|with|before|from|round|in|toward|and|over|of) crowd of\b",r'\1 a crowd of',a).replace('throng of a crowd of','throng of'); a=re.sub(r"\bsome of his [A-Z]\w+'s men\b",'some of his men',a); a=re.sub(r"\b(an?|the), (?=[a-z])",r'\1 ',a)
    a=re.sub(r"\bfirst-century ",'',a); a=re.sub(r"\b(Jesus), a (?:[\w-]+ )*?man of about thirty[^;.]*?(?=, (?:in the|with|both|his|and) |[;.]|$)",r'\1',a); a=re.sub(r" Behind [^.]{3,40}'s only [^.]*\.",'',a); a=re.sub(r"^((?:Two|Three|Four|Five|Six|Seven|Several|Many)\b[^,;.]*? )is (?=\w+ing\b|on |in |at )",r'\1are ',a)
    a=re.sub(r"\b([Aa])(?=(?:ewe|empty|angry)\b)",lambda m:m[1]+' ',a); a=re.sub(r"\b([Aa]) (?=(?:empty|angry)\b)",r'\1n ',a); a=re.sub(r"(\w), (?=(?:brightness|radiance|blaze)\b)",r'\1 ',a); a=a.replace(' in the lower part','')
    a=re.sub(r"\b(stands?|lies?|sits?|hangs?|up|and) one an? (?=[A-Za-z])",r'\1 one ',a); a=re.sub(r"\b([A-Z]\w+) and \1['’]s (?=(?:wife|servant|armor-bearer|mother|father|daughters?|sons?|brothers?|household)\b)",lambda m:m[1]+(' and her ' if SHE.search(m[1]) else ' and his '),a)
    m=re.search(r"(?<=[.!?]) [A-Z][^.]*\.$",a) # a second sentence without a verb: "Late afternoon light, long shadows."
    if m and m.start()>39 and len(m[0].split())<9 and not finite(m[0]): a=a[:m.start()]
    a=re.sub(r"\bfamilies of a crowd of\b",'families of',a); a=re.sub(r"\b(his|her|their) (\w+) of King [A-Z]\w+\b",r'\1 \2',a)
    a=re.sub(r"^(?:Very|Far) (?:high|far) above: (\w)",lambda m:m[1].upper(),a)
    a=re.sub(r"^((?:The|One) \w+ [^,;.:]*\b(?:stands?|lies?|sits?|walks?|speaks?)\b[^,;.:]*), ((?:a|the|one|two) [^,;.:]*\b(?:lies|stands?|sits|hangs?|has)\b)",r'\1, and \2',a)
    if a.startswith('The face of '): a=re.sub(r"\bside of it\b",'side of the face',a)
    a=re.sub(r"^The face of (?=[A-Z]|the |(?:a|an|one) [^,;.]*(?:, [^;.]*, )? ?(?:is|has) (?:\w+ing|his|her)\b)",'',a) # "the face of Joseph is speaking" -> "Joseph is speaking"
    a=re.sub(r"^([A-Z][^,;.]{2,60}?|[A-Z][^;.]{2,60},)(?:['’]s? (?:face|head))? is lifted\b( and (?=(?:quite |very )?(?!lit\b)[a-z]+\b[,;.]))?",lambda m:m[1]+' lifts '+('her' if SHE.search(m[1]) else 'his')+' face'+(', ' if m[2] else ''),a)
    a=re.sub(r"\b([a-z]{4,}), (?:a|an|the|two|three|four) ((?:[\w-]+,? ){0,4})\1\b(,?)",lambda m:m[1]+m[3] if all(w.strip(',').lower() in ADJ or w[0].isupper() or '-' in w for w in m[2].split()) else m[0],a) # "a camel, a tall tan camel,"
    return cap(re.sub(r"\b(\w*(?:ite|ine|door|soldier|servant|priest)s)'s\b",r"\1'",a))
def mend(a):
    """commas between a person and the verb: "King Saul, beats his breast", "Isaiah, on the left points" """
    a=mend0(a); go=lambda w:w in VERB and w.endswith('s') or w in('stand','kneel','look','sit','lie','walk','is','are','has','have')
    a=re.sub(r"^([A-Z][^,;:.]*?) (?:is|are) ((?:\w+ and )?\w+), (\w+)\b",lambda m:f'{m[1]}, {m[2]}, {m[3]}' if go(m[3]) and m[3] not in('is','are') and not finite(m[1]+'.') else m[0],a)
    a=re.sub(r"(^|[.;:] |\bwhile )([A-Za-z][^,;:.]{2,90}), ((?:\w+ly )?)(\w+) (?!of\b)",lambda m:f'{m[1]}{m[2]} {m[3]}{m[4]} ' if go(m[4]) and m[4]!='streams' and not finite(m[2]+'.') and not PLACE.match(m[2][:1].upper()+m[2][1:]) and not re.match(r"(?:At|In|On|By|Under|Before|Behind|From|Inside|Beside|Near|Out|Over|Between|Above|While|As|Through|When|Along|Round|Beyond|Below|Across|Far|Late|Down|Against|With|To|Beneath|Deep|High|Low|Then|And|Here)\b",m[2],re.I) else m[0],a)
    return re.sub(r"^([^,]{2,60}, (?:on the (?:left|right)|in front)) (\w+)\b",lambda m:f'{m[1]}, {m[2]}' if go(m[2]) and not re.search(r"^(?:At|In|On)\b[^,]*$",m[1].split(',')[0]) else m[0],a)
def describe(p,C,B,text=''):
    """p the text a picture was painted from, C people, B blocks, text the words of Scripture spoken in the episode"""
    full={}
    def tok(m):
        k=m[1]; full.update({short(B[k]):B[k]} if k in B else {})
        if k in C: return '⟦'+name(C[k]['name'])+'⟧'
        return '⟦'+short(B.get(k,''))+'⟧'
    who=['⟦'+name(C[k]['name'])+'⟧' for k in re.findall(r'\{([A-Z0-9_]+)\}',p) if k in C]; extra=[]; done=False
    people=[name(C[k]['name']) for k in re.findall(r'\{([A-Z0-9_]+)\}',p) if k in C]; people=people[0] if len(set(people))==1 else ''
    p=re.sub(r'\s+',' ',re.sub(r'\{([A-Z0-9_]+)\}',tok,p)); norm=lambda s:re.sub(r'[^a-z ]','',s.lower()); text=norm(text); out=[]; said=lambda b:norm(b).strip() in text or len(norm(b).split())>5 and any(' '.join(norm(b).split()[i:i+5]) in text for i in range(len(norm(b).split())-4)); place=''; lone=[]; late=''; head=''
    def of(q): return re.sub(r"^"+VIEW+r"(?:(?! of )[^:;.⟦]){0,70}?,? of (?=\S)",'',q,flags=re.I)
    for q in re.split(r'(?<=[.!?])["”]?\s+',p):
        q=q.strip(' ,;'); q=re.sub(r"^(the |just )?(head and shoulders|the face and shoulders|upper body) of (?=⟦)",'',of(q),flags=re.I); m=re.match(r"^⟦([^⟧]*)⟧(,? (seen|in|at|under|from|by|on|with|quiet|small|lit|crowded|wide|bare|far)\b[^:⟦]{0,60})?[.:]?$",q)
        if m and not verbs('X '+q[len(m[1])+2:].strip(' ,')): # a block that stands alone: a place, or an instruction
            if m[1]: lone.append(m[1]); place=place or ('' if out else m[1])
            continue
        if len(q)>12 and '⟦' not in q and norm(q).strip() in text or re.match(r"(and|but|then|so|for|as) (?!(a|an|the) memory)[^:⟦]*$",q,re.I) and not verbs(q[4:]): continue
        if re.search(r"\bbehind( (him|her|them|it))?\.?$",q) and len(q)<70 and not verbs(q): continue
        y=re.sub(r"^(In all,? )?Exactly (?=(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b)",'',q)
        if y!=q and verbs(y) and not re.search(r"\b(picture|frame)\b",y[:45]): q=cap(y)
        if re.match(r'^⟦⟧(,| except| from|: (exactly|only|no|two|three|four|five|one)\b)',q) and not verbs(q): continue
        if not out: q=re.sub(r"^(nothing but|only) ",'',q,flags=re.I)
        for _ in range(3):
            m=re.match(r"^([^:]{2,260}?): +(.+)$",q,re.S)
            if not m: break
            l,r=m[1].strip(),m[2].strip(); l=re.sub(r"^(seen )?from behind,? (?=(an? \w+ of |the )?⟦[^⟧])",'',l,flags=re.I); l0=l; l=re.sub(r"^(⟦[^⟧]+⟧), who ",r'\1 ',l) if re.match(r"(before|behind|beyond|beside|in front of) (him|her|them)\b",r) else l; bare=re.sub(r'[⟦⟧]','',l).strip(' ,'); w=when(bare)
            if not bare or CAMERA.match(bare) or LOOKS.match(bare) or re.match(r'(close|wide|medium|painted|as an? |as something|a memory|memory|a vision|a dream|scene|indoors|outdoors|remembered|imagined|exactly|low,|from (left|right|above|high))\b',bare,re.I) or len(norm(bare))>6 and said(bare): q=r; continue
            if w: place=place or w; q=r; continue
            if PLACE.match(bare) and not verbs(l): place=tidy(l).strip(' ,'); q=r; continue
            if re.match(r"(and|then|so|when|for|but|if|i|you|your|my|let|because|that|whenever|to|may|do|come|please|what|therefore|surely|he|she|they|we|it|never|god|this|none)\b",bare,re.I): q=r; continue
            if re.match(r"^⟦[^⟧]*⟧[.]?$",r) and not CAMERA.match(l) and len(l.split())>3 and not PLACE.match(l): q=l; break
            r=re.sub(r"^(only|just|nothing but|exactly) (?!as\b)",'',of(r))
            if NEG.match(r): q=l; break
            if '⟦' not in l and verbs(l) and re.search(r"⟦[^⟧]",r) and verbs(r): q=r; continue
            if re.match(r"(on|at|in|over|round|before|behind|from|along) (its|it|his|her|their|them|him)\b",r,re.I) and (l.startswith('⟦') or re.match(r'(an?|the|one|two)\b',l,re.I)) and len(l.split())>2: q=cap(l)+': '+r; break
            if re.match(r"(one\b.*\b(the|an)other|both|some\b.*\b(some|one|others)|the (left|right|upper|lower) one)\b",r,re.I) and not verbs(l): q=cap(l)+': '+r; break
            if re.match(r'(his|her|their|its|he|she|they|it|before (him|her|them)|behind (him|her|them)|beyond (him|her|them))\b',r,re.I) and '⟦' in l : q=l+', '+r; break
            if not verbs(l) and (verbs(r) or not re.match(r'(a|an|the|two|three|four|five|many)\b',bare,re.I)): q=r; continue
            break
        q=re.sub(r"^((?:[^:]{2,60}: )?)(an? )?([\w'-]+[ ,-]+){0,5}(view|close-up)\b(?:(?! of )[^:;.⟦]){0,70}? of (?=\S)",r'\1',q,flags=re.I)
        if NEG.match(q.replace('⟦','').replace('⟧','')) or CAMERA.match(q) and not re.search(r'(view|shot|close-up|portrait|and shoulders,?)( only)?( from [^,]*?)?,? of ',q[:90]) or LOOKS.match(q) and not re.match(r'^(seen|shown|viewed)[^,:]*, ',q,re.I): continue
        q=re.sub(r"^(an? )?([\w'-]+[ ,-]+){0,5}(view|shot|close-up|portrait|picture)s?\b(?:(?! of )[^:;.⟦]){0,70}? of (?=\S)",'',q,flags=re.I); q=re.sub(r"^(seen|shown|viewed)[^,:]*, ",'',q,flags=re.I); q=re.sub(r"^(the |just )?(head and shoulders|the face and shoulders|upper body) of (?=⟦)",'',q,flags=re.I)
        one=lone[-1] if lone else ''; one=one if one.split(',')[0].split()[-1:] and one.split(',')[0].split()[-1].lower() in ADJ else one.split(',')[0]
        if lone and not out and not PLACE.match(lone[-1]): q=re.sub(r"\b(round|around|over|above|behind|before|beside|to|of|in|on|below|beyond|inside|toward|past|across|along|through|under|near|from|against) it\b",lambda m:m[1]+' '+one,q,count=1,flags=re.I); q=re.sub(r"^(At|On|In|Around|Along) its ((?:far |very |lower |upper )?[a-z]+)",lambda m:f'{m[1]} the {m[2]} of {one}'.rstrip(' .'),q); q=re.sub(r"^(It|They) (?=\w)",cap(one)+' ',q)
        q=smooth(tidy(q)).strip(' ,;:')
        if not out and people and people not in q.replace('⟦','').replace('⟧',''): # "the band across her forehead" when nobody has been named yet
            m=re.search(r"\b(his|her) (?=[\w-]+)",q)
            if m and not re.search(r"\b(he|she|man|woman|girl|boy|mother|father|son|daughter|wife|king|queen|servant|priest|old|child)\b|⟦",q[:m.start()],re.I): q=cap(q[:m.start()]+people+"'s "+q[m.end():])
        m=re.match(r"^⟦([^⟧]+)⟧(,? (in|at|under|by|from) [^,]*)?$",q)
        if m and not out: lone.insert(0,m[1]+(m[2] or '')); continue
        if len(q.split())<3: continue
        if (out or len(q)<50) and (out and not verbs(q) or BAD.search(q)): continue
        if not out and re.match(r'(he|she|it|its|they|his|her|their|him|both|behind (him|her|them|it)|beside (him|her|them))\b',q.replace('⟦',''),re.I) and not q.startswith('⟦'): late=late or q; continue
        q=whole(q)
        if not verbs(q) and len(q)<90 and not head and not out and not re.search(r"\b(is|are|has|have) ",q): head=q; continue
        if done: extra.append(q); continue
        out.append(q)
        done=len(''.join(out))>95; place0=place if done else ''
    if done: place=place0
    if out and who and not any(w in x for w in who for x in out[:2]) and not any(re.search(re.escape(w[1:-1]),x) for w in who for x in out[:2]): # the place came first: the person belongs in the text
        x=next((x for x in extra+out[2:] if any(w in x for w in who) and finite(clean(x)) and not re.match(r'(he|she|it|they|his|her|their|its|behind (him|her|them)|both|each)\b',x.replace('⟦',''),re.I)),'')
        a,b=clean(out[0]),clean(x)
        if x and finite(a):
            if len(a)+len(b)>205: a=fit(a,204-len(b)) if len(b)<150 else ''
            if len(a)>40 and finite(a): out=[a,x]; place=place if len(a)+len(b)<150 else ''
        elif x and not re.search(r"\b(it|its|these|them|him|the (?:bed|tent|ark|gate|altar|tree))\b",b[:45]): out=[x]
    if head and out and verbs(out[0]):
        h=head.replace('⟦','').replace('⟧','').strip(' .'); place=place or when(h) or (h if PLACE.match(h) else '')
    elif head: out.insert(0,head)
    if not out and late and people: out=[re.sub(r'^(He|She|It|They)\b',people,late)] if re.match('(He|She|It|They)\\b',late) else []
    lone=[known(x,full) for x in lone]
    if not out or len(out)==1 and len(out[0])<42 and not verbs(out[0]):
        x=[y for y in lone if not PLACE.match(y) and len(y.split())>3]; h=clean(out[0]).rstrip('.')+': ' if out else ''
        return mend(fit(clean(h+x[0])) if x else clean(out[0]) if out else '')
    a=mend(clean(whole(fit(clean(out[0])))))
    a=re.sub(r"^([^,;]{2,40} (?:is|are) [a-z]+), ([a-z]+), (?=[a-z]+ing\b)",r'\1 and \2, ',a)
    if place and a and verbs(a):
        w0=re.match(r"[⟦]?([\w'-]+)",out[0]); w0=w0[1] if w0 else ''; proper=bool(re.search(r"(?<![.!?:] )(?<!^)(?<!⟦)\b"+re.escape(cap(w0))+r"\b",p) or any(re.search(r'\b'+re.escape(cap(w0))+r'\b',C[k]['name']) for k in C) or out[0].startswith('⟦') and out[0][1:2].isupper()) and w0.lower() not in ('a','an','the','two','three','four','members','poor')
        place=re.sub(r'[⟦⟧]','',place); pl=place if PLACE.match(place) else ''
        pl=clean(pl).rstrip('.') if pl else ''
        if pl and len(pl)<75 and len(a)+len(pl)<205 and pl.lower() not in a.lower():
            a=a.rstrip('.')+', '+pl[:1].lower()+pl[1:]+'.' if len(a)<125 and not re.search(r'[;:]',a) else pl+', '+(a if proper else a[:1].lower()+a[1:])
    if len(out)>1 and a:
        b=clean(out[1])
        if len(a)+len(b)+1<=(215 if extra else 195) and len(b.split())>3: a+=' '+b
    return mend(a)
