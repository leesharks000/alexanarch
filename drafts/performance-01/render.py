#!/usr/bin/env python3
"""Render play.json with front.md into the working draft of EA-REVFIRST-PERFORMANCE-01."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
P = json.load(open(HERE / 'play.json'))
lines, speakers = P['lines'], P['speakers']
import sys
DEPOSIT = len(sys.argv) > 1   # render.py <front.md> <out.md> <midst number> <circuit number>: the deposited form
front = (pathlib.Path(sys.argv[1]) if DEPOSIT else HERE / 'front.md').read_text(encoding='utf-8').rstrip()
for k, v in {'{PARTS}': len([l for l in lines if 'gk' in l]), '{SPEAKERS}': len(speakers), '{DIRS}': len([l for l in lines if l.get('dir')]), '{SCENES}': len([l for l in lines if 'scene' in l])}.items():
    front = front.replace(k, str(v))
out = [front, '']

# --- Part III: the cast -----------------------------------------------------------------------------------------
first = {}
for l in lines:
    if 'speaker' in l and l['speaker'] not in first:
        first[l['speaker']] = l['ref']
count = {}
for l in lines:
    if 'speaker' in l:
        count[l['speaker']] = count.get(l['speaker'], 0) + len(l['gk'].split())
out += ['# Part III. The cast', '', '*In order of first speaking; with the place of the first part, and the number of words of the text each is given.*', '']
for s in speakers:
    out.append(f'- {s.title() if s != s.upper() else s} · {first[s]} · {count[s]} word{"" if count[s]==1 else "s"}')
out.append('')

MARK = {'reader': '', 'text': '', 'room-text': '', 'inferred': ' °', 'room-inferred': ' †', 'delivery': ' ‡'}

# --- Part IV: the play ------------------------------------------------------------------------------------------
out += ['# Part IV. The play', '', '*The text is Nestle 1904 and the English is Jack Feist\'s (#1854). Headings in capitals, the scene titles and the bracketed directions are the edition\'s; nothing else is. ° the speaker is inferred; † the room\'s line is inferred; ‡ the performer is not the textual speaker (II.9).*', '']
prev = None
for l in lines:
    if 'scene' in l:
        out += [f'## {l["scene"]}', '']; prev = None; continue
    if 'gk' not in l:
        out += [f'*{l["dir"]}*', '']; prev = None; continue
    if l['speaker'] != prev:
        out += [f'**{l["speaker"]}**{MARK[l["basis"]]}', '']
        prev = l['speaker']
    if l.get('dir'):
        out += [f'*{l["dir"]}*', '']
    out += [f'⟨{l["ref"]}⟩ {l["gk"]}', '', l['en_display'], '']

# --- Part V: apparatus ------------------------------------------------------------------------------------------
gw = sum(len(l['gk'].split()) for l in lines if 'gk' in l)
out += ['# Part V. Apparatus', '',
'V.1. The check. The build joins the Greek parts in order and compares them, word for word, with Nestle 1904\'s Revelation as seated in the archive (data/corpora/gnt-nestle1904): ' + f'{gw} words, identical. It joins the English parts in order and compares them with the English of Revelation Last (#1854) run forward: identical, quotation marks aside. ' + f'{len([l for l in lines if "gk" in l])} parts, {len(speakers)} speakers, {len([l for l in lines if l.get("dir")])} directions, {len([l for l in lines if "scene" in l])} scenes. A unit of #1854 is divided only where the speaker changes; each part keeps the unit\'s label.', '',
'V.1a. The marked assignments (II.9).', '', '| Part | Heading | Basis |', '|---|---|---|'] + [f'| {l["ref"]} | {l["speaker"]} | {dict(inferred="speaker inferred", **{"room-inferred": "the room, inferred", "delivery": "delivery"})[l["basis"]]} |' for l in [x for i, x in enumerate(lines) if 'gk' in x and x['basis'] in ('inferred', 'room-inferred', 'delivery') and not any('gk' in y and (y['ref'], y['speaker']) == (x['ref'], x['speaker']) for y in lines[:i])]] + ['',
'V.2. What was changed in ChatGPT\'s v0.1 (Part I), checked on the seated texts.', '',
'- The turn at the fourth strophe was taken on Mizrahi\'s word; it is checked here on 4Q403 1 i 9–29, with the transcription\'s restorations marked (the added phrase is partly restored at the fourth and fifth). Mizrahi is declared and not read; v0.1\'s status line, that the comparison "is checked against his article", is recorded as v0.1\'s report.',
'- v0.1\'s range for the cycle, 4Q403 1 i 9–29, is confirmed on the seated transcription (the cycle opens at line 9; the first blessing begins at line 10). The four witnesses are v0.1\'s report; only 4Q403 is read.',
'- The conventional reading of the title at Thyatira, from Psalm 2, is stated first and in full, with the Psalm checked in the seated Septuagint (Swete).',
'- Added from #1758 v1.4: the length of the fourth letter; the control on the book\'s own sevens, which divide four and three, with the fourth trumpet and the fourth bowl striking the sun; Philo\'s planetary order (Her. 224).',
'- Added, found in checking v0.1\'s own locus: *De vita Mosis* II.103 names the sun\'s place in the lampstand as "ἐν τετάρτῃ χώρᾳ", the fourth.',
'- v0.1 says the mapping of #1758 gives "the morning star" to Thyatira; the mapping\'s planet there is Venus, which it reads partly from the promised morning star (2:28). Restated in the mapping\'s own terms.',
'- Fletcher-Louis 2017 read in the accepted version before it was cited; the claims about Alexander and Newsom are given as his reports. The volume\'s editors (v0.1: Frey and Jost) are not given on the accepted version, and are not given here.',
'- 4Q401 11: the bracketed name checked on the seated transcription.',
'- The elder who explains (5:5; 7:13–14), the room ranked under its elders (Prob. 81), and the reading of 22:19 as binding this book were not in v0.1 or were in it in part; they are The Circuit\'s v1.1 (#1856).',
'- At ChatGPT\'s review of 21 December (v0.3): the thunders kept as sound without words, apart from the silence of 8:1, and the claim that the book elsewhere always gives the words narrowed (14:3; 2:17; 19:12); the messengers named with the voice whose words they give; every assignment marked by its basis (II.9; V.1a); the gift to a station distinguished from the station (Part I §2). ChatGPT\'s statement that it consulted a reproduction of Mizrahi 2018 is recorded as its report.',
'- Barr 1986, Newman 2018, Darby 2023, Miller 2019, Falk 1998, Newsom 1985 and 1998, and Mizrahi 2015 and 2017 are reported by v0.1 and not read here; they are marked so in the list below.', '',
'V.3. Works cited.', '',
'Seated texts: Revelation, Nestle 1904 (data/corpora/gnt-nestle1904); the Septuagint, ed. Swete (#1503); Philo, Opera, ed. Cohn–Wendland (#1505); the Dead Sea Scrolls, Abegg–Bowley–Cook electronic transcriptions (ETCBC Text-Fabric; EA-CORPORA-02/01), 1QS, 4Q401, 4Q403; Josephus, *Bellum Judaicum*.', '',
'Barr, David L. 1986. "The Apocalypse of John as Oral Enactment." *Interpretation* 40.3. https://doi.org/10.1177/002096438604000303 [reported by v0.1; not read]', '',
'Darby, Jonathan. 2023. *Shaping Text Through Song: The Influence of Singing Upon Processes of Textual Interpretation and Variation in the Dead Sea Scrolls*. PhD thesis, University of Manchester. [reported by v0.1; not read]', '',
'Falk, Daniel K. 1998. *Daily, Sabbath, and Festival Prayers in the Dead Sea Scrolls*. Brill. [reported by v0.1; not read]', '',
'Feist, Jack. 2026. *Revelation Last: Revelation Recomposed from End to Beginning, Nothing Added and Nothing Taken Away*. EA-REVFIRST-LAST-01, Alexanarch #1854. [the English of this edition]', '',
'Fletcher-Louis, Crispin. 2002. *All the Glory of Adam: Liturgical Anthropology in the Dead Sea Scrolls*. Leiden: Brill. [not read here]', '',
'Fletcher-Louis, Crispin. 2017. "On Angels, Men and Priests (Ben Sira, the Qumran Sabbath Songs and the Yom Kippur Avodah)." In *Gottesdienst und Engel im antiken Judentum und frühen Christentum*. WUNT II. Tübingen: Mohr Siebeck, 141–166. Accepted version: https://eprints.glos.ac.uk/8598/ [read in the accepted version]', '',
'Miller, Shem. 2019. "Oral Tradition and the Dead Sea Scrolls." *Oral Tradition* 33.1: 3–22. [reported by v0.1; not read]', '',
'Mizrahi, Noam. 2015. "The Cycle of Summons: A Hymn from the Seventh Song of the Sabbath Sacrifice (4Q403 1i 31–40)." *Dead Sea Discoveries* 22.1: 43–67. [reported by v0.1; not read]', '',
'Mizrahi, Noam. 2017. "Earthly Liturgy and Celestial Music: The Poetics of the Cycle of Praises of the Sixth Sabbath Song." In *Gottesdienst und Engel im antiken Judentum und frühen Christentum*, 119–139. [reported by v0.1; not read]', '',
'Mizrahi, Noam. 2018. "The Poetics of Angelic Discourse: Revelation 2–3 and the Songs of the Sabbath Sacrifice." *Journal for the Study of the New Testament* 41.1: 107–123. https://doi.org/10.1177/0142064X18788982 [declared; not read here; ChatGPT reports consulting a reproduction]', '',
'Newman, Judith H. 2018. *Before the Bible: The Liturgical Body and the Formation of Scriptures in Early Judaism*. Oxford University Press. [reported by v0.1; not read]', '',
'Newsom, Carol A. 1985. *Songs of the Sabbath Sacrifice: A Critical Edition*. Atlanta: Scholars Press. [reported by v0.1; not read]', '',
'Newsom, Carol A. 1998. "Shirot ‘Olat Hashabbat." In *Qumran Cave 4. VI: Poetical and Liturgical Texts, Part 1*, DJD XI, 173–401. Oxford: Clarendon. [reported by v0.1; not read]', '',
'Sharks, Lee. 2026. *The Unfinished Original: Revelation and the Generative Architecture of the Testament*. EA-REVFIRST-VISION-01, Alexanarch #1842.', '',
'Sigil, Johannes, and Damascus Dancings. 2026. *In the Midst of the Seven: Philo, the Logos Named and Lived, and the Seven Stations of Revelation*. EA-MIDST-01, Alexanarch #1758 (v1.3; v1.4 in draft).', '',
'Wells, Sparrow. 2026. *The Circuit: Revelation Performed in the Assemblies, and the Letters as the Assembly\'s Answer*. EA-REVFIRST-CIRCUIT-01, Alexanarch #1856 (v1.0; v1.1 in draft).', '',
'## Version notes', '',
'v0.1, 21 December 2026: ChatGPT\'s parallel draft, "The Score of the Testament", supplied by Lee Sharks; byline unassigned.', '',
'v0.2, working draft, 21 December 2026; not deposited. Lee Sharks: "it should have a standalone edition that also transforms revelarion into a play." His rulings for it: Greek with facing English; every word kept, the only additions speaker headings, cues and directions set apart; Sparrow Wells and Jack Feist; v0.1 as the introduction, corrected. Part I corrected (V.2); Parts II–V new.', '',
'v0.3, working draft, 21 December 2026; not deposited. At ChatGPT\'s review of the three drafts, checked on the seated text before use (V.2).', '']
if DEPOSIT:
    mn, cn = sys.argv[3], sys.argv[4]
    text = '\n'.join(out)
    text = text.replace("Alexanarch #1758 (v1.3; v1.4 in draft).", f"Alexanarch #{mn} (v1.4; superseding #1758).")
    text = text.replace("Alexanarch #1856 (v1.0; v1.1 in draft).", f"Alexanarch #{cn} (v1.1; superseding #1856).")
    text = text.replace("- Added from #1758 v1.4:", f"- Added from In the Midst of the Seven v1.4 (#{mn}):")
    text = text.replace("they are The Circuit\'s v1.1 (#1856)", f"they are The Circuit\'s v1.1 (#{cn})")
    text = text.rstrip('\n') + '\n\nv1.0, 21 December 2026: deposited in Grammata: Journal of Operative Philology at Lee Sharks\'s word (20:26, "lets go ahead and version the two and deposit the third"; venue 20:52), with In the Midst of the Seven v1.4 (#' + mn + ') and The Circuit v1.1 (#' + cn + ').\n'
    pathlib.Path(sys.argv[2]).write_text(text, encoding='utf-8')
else:
    (HERE.parent / 'EA-REVFIRST-PERFORMANCE-01-v0.3-draft-2026-12-21.md').write_text('\n'.join(out), encoding='utf-8')
print('play.md', len('\n'.join(out).split()), 'words')
