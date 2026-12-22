#!/usr/bin/env python3
"""Revelation as a play: Nestle 1904 divided into parts, every word kept, with the facing English of
Revelation Last (#1854, Jack Feist) divided at the same places.

Rule: the Greek lines, joined in order, are Nestle 1904's Revelation word for word; the English lines, joined
in order (quotation marks aside), are #1854's English unit for unit. The only additions are speaker headings,
scene headings and stage directions, all in English and set apart in the output.

Inputs: reversed.json (Revelation Last, run forward), the seated Rev.txt. Output: play.json and play.md."""
import json, re, sys, pathlib, unicodedata
from seg import gk_speech_start

HERE = pathlib.Path(__file__).resolve().parent
REV = HERE.parent.parent / 'data/corpora/gnt-nestle1904/text/Rev.txt'
U = list(reversed(json.load(open(HERE / 'reversed.json'))['edition']))

R = 'THE READER'
SEER = 'THE READER, AS THE SEER'
ONE = 'THE ONE IN THE MIDST'
ROOM = 'THE ROOM'

# Who speaks the quoted speech of each unit (the narration around it is the reader's).
SPK = {
 '1:10b–1:11': ONE, '1:17b–1:20': ONE, '4:1b': ONE,
 '4:8b': 'THE FOUR LIVING BEINGS', '4:9–4:11': 'THE TWENTY-FOUR ELDERS',
 '5:2': 'A STRONG ANGEL', '5:5': 'ONE OF THE ELDERS', '5:9–5:10': 'THE LIVING BEINGS AND THE ELDERS',
 '5:11–5:12': 'THE ANGELS AROUND THE THRONE', '5:13': 'EVERY CREATURE', '5:14a': 'THE FOUR LIVING BEINGS',
 '6:1': 'THE FIRST LIVING BEING', '6:3': 'THE SECOND LIVING BEING', '6:5a': 'THE THIRD LIVING BEING',
 '6:6': 'A VOICE AMONG THE LIVING BEINGS', '6:7': 'THE FOURTH LIVING BEING',
 '6:10': 'THE SOULS UNDER THE ALTAR', '6:16–6:17': 'THE KINGS OF THE EARTH, AND ALL WHO HIDE',
 '7:2b–7:3': 'THE ANGEL FROM THE RISING OF THE SUN', '7:10': 'THE GREAT CROWD', '7:11b–7:12': 'THE ANGELS AROUND THE THRONE',
 '7:13': 'ONE OF THE ELDERS', '7:14a': SEER, '7:14b–7:17': 'ONE OF THE ELDERS',
 '8:13': 'AN EAGLE IN MIDHEAVEN', '9:13b–9:14': 'A VOICE FROM THE HORNS OF THE ALTAR',
 '10:4b': 'A VOICE OUT OF HEAVEN', '10:5–10:7': 'THE STRONG ANGEL', '10:8': 'A VOICE OUT OF HEAVEN',
 '10:9b': 'THE STRONG ANGEL', '10:11': 'THE STRONG ANGEL AND THE VOICE', '11:1–11:3': 'THE VOICE WITH THE REED',
 '11:12a': 'A LOUD VOICE OUT OF HEAVEN', '11:15b': 'LOUD VOICES IN HEAVEN', '11:16–11:18': 'THE TWENTY-FOUR ELDERS',
 '12:10–12:12': 'A LOUD VOICE IN HEAVEN', '13:4b': 'THE WHOLE EARTH',
 '14:6–14:7': 'AN ANGEL FLYING IN MIDHEAVEN', '14:8': 'A SECOND ANGEL', '14:9–14:11': 'A THIRD ANGEL',
 '14:13': 'A VOICE OUT OF HEAVEN', '14:15': 'AN ANGEL FROM THE TEMPLE', '14:18': 'THE ANGEL WHO HAS POWER OVER FIRE',
 '15:3–15:4': 'THE CONQUERORS, ON THE SEA OF GLASS', '16:1': 'A LOUD VOICE FROM THE TEMPLE',
 '16:5–16:6': 'THE ANGEL OF THE WATERS', '16:7': 'THE ALTAR', '16:17b': 'A LOUD VOICE FROM THE THRONE',
 '17:1b–17:2': 'THE ANGEL WITH THE BOWL', '17:7–17:14': 'THE ANGEL WITH THE BOWL', '17:15–17:18': 'THE ANGEL WITH THE BOWL',
 '18:2–18:3': 'AN ANGEL WITH GREAT AUTHORITY', '18:4–18:8': 'ANOTHER VOICE OUT OF HEAVEN',
 '18:21b–18:24': 'A STRONG ANGEL', '19:1–19:2': 'A GREAT CROWD IN HEAVEN', '19:3': 'A GREAT CROWD IN HEAVEN',
 '19:4': 'THE ELDERS AND THE LIVING BEINGS', '19:5': 'A VOICE FROM THE THRONE', '19:6–19:8': 'A GREAT CROWD IN HEAVEN',
 '19:9a': 'THE ANGEL WITH THE BOWL', '19:9b': 'THE ANGEL WITH THE BOWL', '19:10b': 'THE ANGEL WITH THE BOWL',
 '19:17b–19:18': 'AN ANGEL STANDING IN THE SUN', '21:3–21:4': 'A LOUD VOICE FROM THE THRONE',
 '21:5a': 'THE ONE SEATED ON THE THRONE', '21:5b': 'THE ONE SEATED ON THE THRONE', '21:6–21:8': 'THE ONE SEATED ON THE THRONE',
 '21:9': 'THE ANGEL WITH THE BOWL', '22:6': 'THE ANGEL WITH THE BOWL', '22:9': 'THE ANGEL WITH THE BOWL',
 '22:10–22:11': 'THE ANGEL WITH THE BOWL', '22:17a': 'THE SPIRIT AND THE BRIDE', '22:17b': ROOM, '22:20a': ONE,
}
# Units without quotation marks that are not the reader's.
WHOLE = {'16:15': ONE, '22:20b': ROOM, '22:7': ONE, '22:12–22:13': ONE, '22:16': ONE}

CITIES = [('Ἐφέσῳ', 'EPHESUS'), ('Σμύρνῃ', 'SMYRNA'), ('Περγάμῳ', 'PERGAMUM'), ('Θυατείροις', 'THYATIRA'),
          ('Σάρδεσιν', 'SARDIS'), ('Φιλαδελφίᾳ', 'PHILADELPHIA'), ('Λαοδικίᾳ', 'LAODICEA')]

# Explicit divisions: label -> [(speaker, Greek words that begin the part, English words that begin it, direction)]
# The first part begins at the start of the unit (cuts None).
SPEC = {
 '1:5b–1:6': [(R, None, None, None), (ROOM, 'ἀμήν.', 'Amen.', None)],
 '1:10b–1:11': [(R, None, None, None), (ONE, 'Ὃ βλέπεις', '“Write', '[from behind the reader]')],
 '1:7': [(R, None, None, None), (ROOM, 'ναί, ἀμήν.', 'Yes. Amen.', None)],
 '1:8': [('THE LORD GOD', None, None, None), (R, 'λέγει Κύριος', 'says the Lord God', None)],
 '5:14a': [(R, None, None, None), ('THE FOUR LIVING BEINGS', 'Ἀμήν,', '“Amen.”', None)],
 '7:11b–7:12': [(R, None, None, None), ('THE ANGELS AROUND THE THRONE', 'Ἀμήν, ἡ εὐλογία', '“Amen. Blessing', None)],
 '10:5–10:7': [(R, None, None, None), ('THE STRONG ANGEL', 'ὅτι χρόνος', '“There will be', '[swearing, the right hand raised]')],
 '14:13': [(R, None, None, None), ('A VOICE OUT OF HEAVEN', 'Γράψον', '“Write:', None),
           ('THE SPIRIT', 'ναί, λέγει τὸ Πνεῦμα,', 'Yes, says the Spirit,', None)],
 '15:3–15:4': [(R, None, None, None), ('THE CONQUERORS, ON THE SEA OF GLASS', 'Μεγάλα καὶ', '“Great and', '[with harps]')],
 '18:9–18:10': [('ANOTHER VOICE OUT OF HEAVEN', None, None, None), ('THE KINGS OF THE EARTH', 'Οὐαὶ οὐαί,', '‘Woe, woe,', '[far off]')],
 '18:11–18:17a': [('ANOTHER VOICE OUT OF HEAVEN', None, None, None), ('THE MERCHANTS OF THE EARTH', 'Οὐαὶ οὐαί,', '‘Woe, woe,', '[far off, weeping]')],
 '18:17b–18:19': [('ANOTHER VOICE OUT OF HEAVEN', None, None, None), ('THE SHIPMASTERS AND SAILORS', 'Τίς ὁμοία', '‘What city', '[far off]'),
                  ('ANOTHER VOICE OUT OF HEAVEN', 'καὶ ἔβαλον χοῦν', 'And they threw dust', None),
                  ('THE SHIPMASTERS AND SAILORS', 'Οὐαὶ οὐαί,', '‘Woe, woe,', '[dust on their heads]')],
 '18:20': [('ANOTHER VOICE OUT OF HEAVEN', None, None, None)],
 '19:6–19:8': [(R, None, None, None), ('A GREAT CROWD IN HEAVEN', 'Ἁλληλουϊά, ὅτι', '“Hallelujah', None), (R, 'τὸ γὰρ βύσσινον', 'For the fine linen', None)],
 '19:4': [(R, None, None, None), ('THE ELDERS AND THE LIVING BEINGS', 'Ἀμήν, Ἁλληλουϊά.', '“Amen. Hallelujah.”', None)],
 '22:18–22:19': [(R, None, None, '[to the room]')],
 '22:21': [(R, None, None, '[to the room]')],
 '13:9–13:10': [(R, None, None, '[to the room]')],
 '13:18': [(R, None, None, '[to the room]'), (R, 'καὶ ὁ ἀριθμὸς', 'And its number', '[the one in the room who can count, counts]')],
}
# The seven letters: the one in the midst gives the command; the messenger of the assembly gives the letter.
for city, name in CITIES:
    lab = [u['source_label'] for u in U if city in u['text'] and 'γράψον' in u['text']][0]
    msg = f'THE MESSENGER OF {name}, FOR THE ONE IN THE MIDST'
    SPEC[lab] = [(ONE, None, None, None), (msg, 'Τάδε λέγει', 'These are the words', f'[The messenger of {name.title()} rises.]'),
                 (msg, 'Ὁ ἔχων οὖς', 'Whoever has an ear', '[to the room]')]
# Where the call to hear precedes the promise (the first three letters) the promise is the last part.
for city, name in CITIES[:3]:
    lab = [u['source_label'] for u in U if city in u['text'] and 'γράψον' in u['text']][0]
    msg = f'THE MESSENGER OF {name}, FOR THE ONE IN THE MIDST'
    SPEC[lab].append((msg, 'Τῷ νικῶντι' if city != 'Σμύρνῃ' else 'Ὁ νικῶν', 'To the one who conquers' if city != 'Σμύρνῃ' else 'The one who conquers', None))

# Directions placed before a unit (by label), and scene headings.
BEFORE = {
 '1:1a': '[Night. The assembly sits by age in ranks, the young below the elders. One reader, with the book. Seven messengers, one from each assembly. Among the elders, one who will explain.]',
 '1:3': '[The reader to the room.]',
 '5:5': '[One of the elders comes forward.]',
 '7:13': '[One of the elders comes forward.]',
 '10:4a': '[The seven thunders sound. Their words are not given.]',
 '10:10a': '[The reader takes the little book from the angel.]',
 '16:15': '[breaking in]',
 '22:16': '[First light. The morning star.]',
}
AFTER = {'8:1': '[Silence in the room, as long as it can be kept.]'}
AFTER_ALL = '[The room stands, faces the east, and the reader closes the book.]'
SCENES = [
 ('1:1a', 'Prologue'), ('1:9', 'I. The one in the midst, and the seven letters'), ('4:1a', 'II. The throne and the book'),
 ('6:1', 'III. The seven seals'), ('8:2a', 'IV. The seven trumpets'), ('12:1–12:2', 'V. The woman, the dragon and the two beasts'),
 ('15:1', 'VI. The seven bowls'), ('17:1a', 'VII. Babylon'), ('19:11', 'VIII. The rider, the thousand years, the city'),
 ('22:6', 'Epilogue'),
]
SCENE_AT = dict(SCENES)

def cut_greek(text, marker, start):
    """Index of `marker` in text at a word boundary, at or after start."""
    i = start
    while True:
        j = text.find(marker, i)
        assert j >= 0, (marker, text[start:start + 80])
        if j == 0 or text[j - 1] == ' ':
            return j
        i = j + 1

def parts_of(u):
    lab, g, e = u['source_label'], u['text'], u['en']
    if lab in SPEC:
        spec = SPEC[lab]
    elif lab in WHOLE:
        spec = [(WHOLE[lab], None, None, None)]
    elif '“' in e:
        w = g.split(); s = gk_speech_start(w)
        assert s is not None, lab
        pre = e[:e.index('“')]
        if pre.strip():
            spec = [(R, None, None, None), (SPK[lab], ' '.join(w[s:s + 2]), '“', None)]
        else:
            spec = [(SPK[lab], None, None, None)]
    else:
        spec = [(R, None, None, None)]
    gi, ei = [0], [0]
    for sp, gc, ec, _ in spec[1:]:
        gi.append(cut_greek(g, gc, gi[-1] + 1))
        j = e.find(ec, ei[-1] + 1); assert j >= 0, (lab, ec); ei.append(j)
    gi.append(len(g)); ei.append(len(e))
    out = []
    for k, (sp, gc, ec, dr) in enumerate(spec):
        out.append({'speaker': sp, 'gk': g[gi[k]:gi[k + 1]].strip(), 'en': e[ei[k]:ei[k + 1]].strip(), 'dir': dr, 'ref': lab})
    return out

# The basis of each assignment (Part II.9). Default: the text names the speaker, in its frame or by self-naming.
INFERRED = {'16:15', '22:7', '22:12–22:13', '22:20a', '10:11', '11:1–11:3', '19:9a', '19:9b', '19:10b', '22:6', '22:9', '22:10–22:11'}
ROOM_INFERRED = {'1:5b–1:6', '1:7', '22:20b'}
REPORTED = {'THE KINGS OF THE EARTH', 'THE MERCHANTS OF THE EARTH', 'THE SHIPMASTERS AND SAILORS'}
def basis(sp, ref):
    if sp == R: return 'reader'
    if sp == ROOM: return 'room-inferred' if ref in ROOM_INFERRED else 'room-text'
    if sp.startswith('THE MESSENGER OF') or sp == SEER or sp in REPORTED: return 'delivery'
    if ref in INFERRED: return 'inferred'
    return 'text'

def clean_en(s):
    # quotation marks belong to the reported-speech form; a part spoken by its own speaker drops them
    return s.strip().strip('“”‘’').replace('”', '').replace('“', '').strip() if s else s

lines = []
for u in U:
    lab = u['source_label']
    if lab in SCENE_AT:
        lines.append({'scene': SCENE_AT[lab]})
    if lab in BEFORE:
        lines.append({'dir': BEFORE[lab]})
    for p in parts_of(u):
        p['en_display'] = p['en'] if p['speaker'] == R and '“' not in p['en'] and '‘' not in p['en'] else clean_en(p['en'])
        # the reader's narration keeps any quoted words that remain inside it
        if p['speaker'] == R:
            p['en_display'] = p['en'].rstrip()
            if p['en_display'].endswith('“'):
                p['en_display'] = p['en_display'][:-1].rstrip()
        p['basis'] = basis(p['speaker'], lab)
        lines.append(p)
    if lab in AFTER:
        lines.append({'dir': AFTER[lab]})
lines.append({'dir': AFTER_ALL})

# --- checks ---------------------------------------------------------------------------------------------------
src = ' '.join(l.split('\t', 1)[1].strip() for l in REV.read_text(encoding='utf-8').splitlines() if l.strip())
gk = ' '.join(l['gk'] for l in lines if 'gk' in l)
assert gk.split() == src.split(), 'Greek does not restore Nestle 1904'
en_src = ' '.join(u['en'] for u in U)
en = ' '.join(l['en'] for l in lines if 'en' in l)
assert en.split() == en_src.split(), 'English does not restore #1854'
print('Greek restores Nestle 1904:', len(src.split()), 'words;', 'English restores #1854:', len(en_src.split()), 'words')
speakers = []
for l in lines:
    if 'speaker' in l and l['speaker'] not in speakers:
        speakers.append(l['speaker'])
print(len([l for l in lines if 'gk' in l]), 'parts;', len(speakers), 'speakers;', len([l for l in lines if l.get('dir')]), 'directions')
json.dump({'lines': lines, 'speakers': speakers}, open(HERE / 'play.json', 'w'), ensure_ascii=False, indent=1)
