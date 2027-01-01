# Brief: /non rows, wave 3 of the 2027-01-01 batch (the received works and loci), with the wiki layer

Read `BRIEF-NEW-ROWS-20270101-WAVE2.md` whole and follow it, and everything it directs you to read; its rules govern
unchanged. ROW and its T are given in your task (T is the bare Google AI Overview capture `ROW-bare-aio-20270101`,
seated 2027-01-01). Three of these T's were seated with location personalization cut at intake (genesis-fiat,
lhc-trigger-foreclosure, howl-and-other-poems): the `[location removed]` markers are the seated text; read the analysis's
point on the contamination and carry it into the row's notes as a fact about T; never try to recover what was cut.

## The wiki layer (operator, 2027-01-01 15:04 and 15:16 EST; v0.11 draft §4.14)
"the main /non article ... should have more embedded links, like a wiki" / "the main /non entry should have images, too,
gathered from a store of openly licensed images like unprimed chatgpt does, and the intake and generation process should
cover embedded links, images, and formatting - bullets headings etc". The KO (the article, `composition.knowledge_object`
or wherever your row template keeps `ko`) carries, beside its `sentences`:

- `sections`: `[{"para": n, "head": "…", "form": "prose"|"list"}]` — a heading for each paragraph group the article has
  (most have five to ten); `form: "list"` renders that paragraph's sentences as bullets, for material that is a list in
  kind (editions, senses, dates, the homonyms). Headings are plain and descriptive, like the heteronymy-dodecad row's.
- per sentence, `links`: `[{"text": "<exact substring of the sentence>", "href": "<url>", "title": "…"}]` — the field's own
  sources where a sentence rests on them (Wikipedia, the edition, Perseus, the journal), the seated text on
  alexanarch (`/s/records/N/` or the originals library) where it quotes one. #N deposit numbers and other /non entity
  names are linked by the builder; do not duplicate them. At most one link per phrase, a few per paragraph.
- `images`: up to three, `[{"src": "<direct file URL on upload.wikimedia.org>", "page": "<the Commons file page>",
  "title": "…", "author": "…", "license": "…", "license_url": "…", "caption": "…", "after_para": n}]` — openly licensed
  or public-domain images from Wikimedia Commons only (a manuscript page, the papyrus, an edition's title page, an
  instrument, the author's portrait where the entity is a person). Read author and licence from the Commons file page
  itself (WebFetch); if it cannot be read, leave the image out. No photographs of living people. No images of the
  archive's own materials. Record each in the row's ledger of sources as fetched.

Check by running `scripts/build_non.py --check` and by reading your page's rendered HTML (the builder writes nothing
with --check; the session builds).

## Final message
As the contested-basins brief's, plus the count of sections, links and images, and each image's licence.
