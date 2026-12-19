# EA-CORPORA-49: the sound seating (assembled, not seated)

Assembled 2026-12-19 for the Listening Room write-up, at the author's word (13:28 EST): "in preparation for the listening room write up lets assemble a big ea-corpora seating of musicology ancient and modern, aural archives, and so on - review a life in sound draft and assemble whatever is available to seat".

The write-up's frame (A Life in Sound, v0.3, 13 December) asks its §8 to compare: sustained self-recording across a life; personal sound archives, and how they were found and kept; improvisational practice and its records; machine-addressable archives; archives ordered by the life rather than the release. The seating gathers the primaries for those lines that are public domain or openly licensed, in the language they were written in.

## Status

Thirty-seven seats are built in a staging folder (`build_seats49.py <stage> <seats>`), each with its `source.json`, `MANIFEST.sha256`, the originals as served and the text, and its loci checked. Nothing is in `data/corpora/` yet. Seating, the deposit (byline and venue to be asked; EA-CORPORA-44 to 48 went under Rebekah Cranes, in Alexanarch) and the TLL card wait for the author's word.

## The seats

1. **The Greek theory of music** (First1KGreek TEI, CC BY-SA 4.0): Aristoxenus, Elementa harmonica (Macran 1902); Nicomachus, Harmonicum enchiridion and Excerpta (Jan 1895); Ptolemy, the 'Musica' excerpt (Jan); the Sectio canonis (Menge 1916; Jan).
2. **The Greek theory of music** (Internet Archive): Jan, Musici scriptores Graeci (1895); Jan, melodiarum reliquiae (1899), the surviving notated melodies; Aristides Quintilianus (Jahn 1882); Philodemus, De musica (Kemke 1884); [Plutarch], De la musique (Weil–Reinach 1900); Wallis, Opera mathematica III (1699), Ptolemy's Harmonica whole with Porphyry's commentary and Bryennius.
3. **Latin and medieval**: Boethius (Friedlein 1867); Martianus Capella IX (Eyssenhardt 1866); Isidore, Etymologiae III (Lindsay 1911); Guido, Micrologus (Hermesdorff 1876); Gerbert, Scriptores III (1784); Coussemaker, Scriptores II (1867).
4. **The founding of musicology**: Rousseau, Dictionnaire (1768); Burney, General History I (1776); Forkel, Allgemeine Geschichte I (1788); Hanslick, Vom Musikalisch-Schönen (1854; the 1922 printing, Gutenberg); Helmholtz, Tonempfindungen (1865); Gevaert (1875); Westphal (1883); Stumpf, Tonpsychologie I–II (1883, 1890); the Vierteljahrsschrift für Musikwissenschaft I (1885), with Adler's "Umfang, Methode und Ziel"; Stumpf, Die Anfänge der Musik (1911); Busoni, Entwurf (1916, Gutenberg).
5. **Recording**: Edison, "The Phonograph and Its Future" (1878), the family record; Du Moncel (1878); Guyau, "La mémoire et le phonographe" (1880).
6. **The first sound archives and recorded song**: Fewkes, Passamaquoddy and Zuni (1890), the first field recordings; Fletcher, Omaha Indian Music (1893); Abraham and Hornbostel (1904), the Berlin Phonogramm-Archiv; the Vienna Phonogramm-Archiv's report IX (1906); Densmore, Chippewa Music I–II (1910, 1913) and Teton Sioux Music (1918).

## Not seated, and why

- **Held for the author's ruling:** Düring, Die Harmonielehre des Klaudios Ptolemaios (Göteborg, 1930), the critical edition of the Harmonica. Public domain in the United States since 1 January 2026; the only Archive copy (die-harmonielehre-des-klaudios-ptolemaios) was uploaded under a Z-Library file name. Porphyry's commentary in Düring (1932) is still in copyright in the United States until 2028.
- **Not found in a seatable copy:** Augustine, De musica (no Migne PL 32 or Maurist volume with it located on the Archive); Rilke, "Ur-Geräusch" (1919; Wikisource holds only a LibriVox recording); Charles Cros's sealed letter (1877) and Scott de Martinville's phonautograph papers (1857), on Gallica, which this workspace cannot reach (Du Moncel 1878 recounts both); Abraham and Hornbostel, "Über die Bedeutung des Phonographen für vergleichende Musikwissenschaft" (Zeitschrift für Ethnologie, 1904) and Hornbostel and Sachs, "Systematik der Musikinstrumente" (1914); Exner's founding report of the Vienna archive (1900).
- **Declared, not pursued (in copyright or paywalled):** the modern literature of sound studies and the archive, among it Jonathan Sterne, The Audible Past (2003); Friedrich Kittler, Grammophon Film Typewriter (1986); Erika Brady, A Spiral Way (1999); and Adorno's writings on the record after 1930.
- **Already seated:** Plato (Republic, Laws, Timaeus), Aristotle (Politics VIII, Problemata XIX), Athenaeus (book XIV), Benjamin (the Kunstwerk essay) and the Zeitschrift für Sozialforschung are on the shelf already.

## Files

| File | What it is |
|---|---|
| `build_seats49.py` | Builds every seat (First1KGreek TEI, Archive, Gutenberg) and checks its loci. |
| `ia-metadata.json` | The Archive's catalogue record of every identifier carried. |
| `tei-commits.txt` | The First1KGreek and Perseus commits read. |
