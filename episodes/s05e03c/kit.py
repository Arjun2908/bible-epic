from cast import C, B, VOICES
B['GODLIGHT'] = "a soft, clear golden-white light that falls from above the picture"
B['TOMB'] = "a low, dark opening of a tomb cut into a pale limestone hillside, with a big rough round stone beside it; no masonry, no columns, no writing"
B['PRULERS'] = "Philistine rulers, clean-shaven, hard-faced men in long dark-red and blue fringed robes with bronze armlets, each wearing a feather crown, a plain bronze head band with a dense ring of short, stiff, upright reddish-brown feathers"
STILLS, CLIPS = [], []
END = " Camera holds perfectly steady: no zoom, no push-in, no pull-back. Keep the oil-painting look and the same faces. No new people or objects appear."
def R(key, refs, extra):
    i = C[key]['ref'][5:-4]
    STILLS.append({'id': i, 'tag': 'REF', 'refs': refs, 'prompt': "Character reference sheet of {%s}: full-body front view and a head-and-shoulders portrait side by side, plain warm-grey background. %s {SHEETBG}." % (key, extra)})
def S(i, verses, tag, refs, prompt, motion, flags='', dur=6):
    STILLS.append({'id': i, 'verses': verses, 'tag': tag, 'refs': refs, 'prompt': prompt})
    m = 'Animate this painting. ' + motion
    if 'L' in flags: m += ' Lips barely part: the mouth never opens wide and no teeth show.'
    if 'DAVID_K' in refs or 'DAVID_C' in refs: m += ' The dark-blue mantle hangs still against his body; it does not blow, lift or spread.'
    if 'ARK' in refs: m += ' The golden chest and its two winged figures are rigid metal: they do not move, change or glow.'
    if refs: m += ' Eyes stay natural and do not glow.'
    m += ' The air stays clear: no dust, no smoke, no mist.'
    CLIPS.append({'id': 'V-' + i, 'from': i, 'duration': dur, 'prompt': m + END})
