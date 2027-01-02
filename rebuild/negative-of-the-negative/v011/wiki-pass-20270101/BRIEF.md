# Brief: the retroactive wiki-layer pass over the older /non articles (2027-01-01)

Operator, 2027-01-01 19:16 EST: "lets do the pass" — the pass requested earlier the same day ("after we complete these
rounds"): the older /non articles get the wiki layer that wave 3 carries (v0.11 draft §4.14,
rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md; the wave-3 brief's section "The wiki layer", same folder).

## What you do, per row (datasets/negative-of-the-negative/v2/rows/<key>.json, the article is objects.KO)
Read the whole article (KO.sentences, in order) and the row's sources (field_sources, ledgers/<key>/, intake/<key>-*/sources/)
before adding anything. The layer is PRESENTATION ONLY: it adds no claim. Never change a sentence's text, n, para or claims,
never add or remove sentences, never touch any other part of the row.

1. `KO.sections`: one entry per paragraph (para value), `{"para": n, "head": "…", "form": "prose"|"list"}`. Headings plain and
   descriptive, in the article's own terms (see rows/heteronymy-dodecad.json, rows/compression.json). `form: "list"` only for a
   paragraph that is a list in kind (editions, senses, dates, homonyms, a run of named projects). If the row already has
   sections, keep them as they are.
2. per sentence `links`: `[{"text": "<exact substring of the sentence>", "href": "<url>", "title": "…"}]`. Point to the field's
   own sources where the sentence rests on them — prefer URLs the row itself holds (its fetch records, field sources, the
   ledger); Wikipedia / Perseus / the edition / the journal / the project's own site where the sentence names it; the
   seated text on alexanarch (`https://www.alexanarch.org/s/records/N/`) only where the sentence quotes a deposit by
   wording other than "#N". Do NOT link "#N" numbers or other /non entity names: the builder does. At most one link per
   phrase; a few per paragraph; no invented URLs — a Wikipedia URL you add must exist (check with
   `curl -sG https://en.wikipedia.org/w/index.php --data-urlencode "title=<Title>" --data-urlencode action=raw -A "alexanarch-seating/1.0 (https://www.alexanarch.org)" | head -c 200`; a redirect page counts).
3. `KO.images`: zero to three, openly licensed or public-domain files on Wikimedia Commons only:
   `{"src": "https://upload.wikimedia.org/wikipedia/commons/<h>/<hh>/<Name>", "page": "https://commons.wikimedia.org/wiki/File:<Name>",
   "title", "author", "license", "license_url" (omit only for public domain), "caption", "after_para": n, "read": "…", "added": "…"}`.
   Subjects: a manuscript page, a papyrus, an edition's title page, a historical photograph, an instrument, a portrait of a
   historical (dead) person the entity is. NOT: photographs of living people; logos or trademarked marks; the archive's own
   materials; a picture merely decorative. Many rows (databases, tools, the archive's own entities) rightly get no image:
   say so in `KO.images_note` in one sentence.
   READ author and licence from the file page's wikitext ONLY, by
   `curl -sG https://commons.wikimedia.org/w/index.php --data-urlencode "title=File:<Name>" --data-urlencode action=raw -A "alexanarch-seating/1.0 (https://www.alexanarch.org)"`
   and SAVE that wikitext to `datasets/negative-of-the-negative/v2/intake/<key>-wiki-20270101/sources/IMG-<Name>.wikitext.txt`.
   The src path: h = md5(Name with spaces as underscores)[0], hh = [:2]. Finding candidate files: Commons search via
   `curl -sG https://commons.wikimedia.org/w/index.php --data-urlencode search="<terms>" --data-urlencode ns6=1 --data-urlencode fulltext=1 -A …`
   or a Wikipedia article's raw wikitext (its infobox/File: lines). Commons rate-limits (HTTP 429): sleep 3 s between
   Commons requests, back off 30 s on a 429, give up on an image after three tries and note it in images_note.
   `read`: how you read it (the file page's wikitext, fetched 2027-01-01 by curl, saved as …). `added`: "by the wiki-layer pass,
   2027-01-01 (operator 19:16 EST: 'lets do the pass'); presentation only (§4.14), no claim".
4. Check: `python3 rebuild/negative-of-the-negative/v011/wiki-pass-20270101/check_wiki_layer.py <key> …` must print ok for
   each of your rows. Write rows with `json.dump(..., ensure_ascii=False, indent=1)` and a trailing newline, as they are now
   (check `git diff --stat` shows only your rows and your intake folders).

## Do not
Run scripts/build_non.py, non_axn.py or any builder (the session builds once at the end; parallel builds have run the
machine out of memory). Commit, push, or touch files outside your rows, their new intake/<key>-wiki-20270101/ folders and
(for images tried) ledgers/<key>/field.json's `images_attempted`. Use git checkout/reset/stash. Gender Lee Sharks.
Name the archive's former correspondent. Write any person's legal name that is not on the row already.

## Final message
Per row: sections, links, images (each image's file and licence) or the images_note; any row you could not finish and why.
