"""The composed objects of the /non row howl-and-other-poems (2027-01-01): KO (with the wiki layer: section heads and
forms, per-sentence links), KO_B, P, P_B, the translation groups, the moves of the delta and the kernel choices. Read by
build_row.py. Composed from the ledgers (claims.py), never from the transcript (§4). Equal-terms case (ρ = extends):
one claim space, the field's and the archive's claims ordered together by dependency and genealogy (§4.1, §4.7).
Ginsberg's poems are quoted at most by a short phrase (the brief)."""

W = "https://en.wikipedia.org/wiki/"
REC = "https://www.alexanarch.org/s/records/"

# section heads (§4.14): (head, form)
SENSES = [("The book", "prose"), ("Publication", "prose"), ("The 1957 trial", "prose"),
          ("Arrangement, dedication and introduction", "prose"), ("The other poems", "prose"),
          ("Themes and readings", "prose"), ("Standing", "prose"), ("The King of May and Pearl and Other Poems", "prose"),
          ("Editions and routes to the text", "list"), ("Names and neighbours", "list"), ("Compositions at the address", "prose")]

def L(text, href, title=None):
    d = {"text": text, "href": href}
    if title: d["title"] = title
    return d

# (para, text, claims, links)
KO = [
 # 0 The book
 (0, "Howl and Other Poems is a collection of poems by Allen Ginsberg, published by City Lights Books in San Francisco in the autumn of 1956 as number four of the Pocket Poets Series, with an introduction by William Carlos Williams.",
  ["F1", "F37", "F20", "D1656-21", "D1656-13"],
  [L("Allen Ginsberg", W + "Allen_Ginsberg", "Wikipedia: Allen Ginsberg"), L("City Lights Books", W + "City_Lights_Bookstore", "Wikipedia: City Lights Bookstore"),
   L("Pocket Poets Series", W + "City_Lights_Pocket_Poets_Series", "Wikipedia: City Lights Pocket Poets Series"),
   L("William Carlos Williams", W + "William_Carlos_Williams", "Wikipedia: William Carlos Williams")]),
 (0, "It carries Ginsberg's most famous poem, \"Howl\", with the \"Footnote\" that closes it and a group of shorter poems, and it is held one of the principal works of the Beat Generation; its publisher calls it \"the prophetic book that launched the Beat Generation\".",
  ["F2", "F39", "F20", "F35"],
  [L("most famous poem", "/non/howl/", "/non: Howl"), L("Beat Generation", W + "Beat_Generation", "Wikipedia: Beat Generation")]),
 (0, "In the archive's account of its mantles the book is the founding work of the King of May, \"the work in which the Ginsberg position stands\"; the title takes its public form from the Prague students' election of May 1965, and on that account the book bears it and the election does not replace the book.",
  ["D1652-01", "D1656-01", "D1656-02"],
  [L("King of May", REC + "1652/", "#1652, the King of May mantle object")]),
 # 1 Publication
 (1, "Ginsberg first performed Part I of \"Howl\" at the Six Gallery reading in San Francisco on 7 October 1955, with Philip Lamantia, Gary Snyder, Philip Whalen and Michael McClure reading and Kenneth Rexroth introducing them.",
  ["F41", "F24"],
  [L("Six Gallery reading", W + "Six_Gallery_reading", "Wikipedia: Six Gallery reading")]),
 (1, "Lawrence Ferlinghetti, who ran City Lights, offered to publish the poem soon afterwards, telegramming Ginsberg in the words of Emerson's response to Leaves of Grass.",
  ["F8", "F25"],
  [L("Lawrence Ferlinghetti", W + "Lawrence_Ferlinghetti", "Wikipedia: Lawrence Ferlinghetti"), L("Leaves of Grass", W + "Leaves_of_Grass", "Wikipedia: Leaves of Grass")]),
 (1, "The two first assumed that \"Howl\" would fill the book; since the poem and its \"Footnote\" were too short for a volume, Ginsberg added similar poems completed at the time.",
  ["F9", "F39"], []),
 (1, "The reference articles date the publication differently: Wikipedia's article on the book gives 1 November 1956, its article on the poem gives 1 October 1956 and \"the fall of 1956\", and the publisher gives 1956.",
  ["F1", "F38", "F37", "F20"],
  [L("article on the book", W + "Howl_and_Other_Poems", "Wikipedia: Howl and Other Poems"), L("article on the poem", W + "Howl_(poem)", "Wikipedia: Howl (poem)")]),
 # 2 The trial
 (2, "When the first edition arrived from its British printers, United States Customs seized it as obscene, 520 copies on 25 March 1957.",
  ["F26", "F42"], []),
 (2, "On 3 June the City Lights Bookstore manager, Shigeyoshi (Shig) Murao, was arrested for selling the book to an undercover San Francisco police officer, and Ferlinghetti was arrested and charged with obscenity for publishing it.",
  ["F43", "F26", "F4"],
  [L("Shigeyoshi (Shig) Murao", W + "Shigeyoshi_Murao", "Wikipedia: Shigeyoshi Murao")]),
 (2, "The defence, made with the American Civil Liberties Union, called literary and academic witnesses, nine of whom testified for the poem.",
  ["F27", "F45", "F44"],
  [L("American Civil Liberties Union", W + "American_Civil_Liberties_Union", "Wikipedia: American Civil Liberties Union")]),
 (2, "On 3 October 1957 Judge Clayton W. Horn found Ferlinghetti not guilty and held the work not obscene; the publisher gives the judge's phrase as \"redeeming social significance\", Wikipedia as \"redeeming social importance\".",
  ["F5", "F28", "F45"],
  [L("Clayton W. Horn", W + "Clayton_W._Horn", "Wikipedia: Clayton W. Horn")]),
 (2, "The publicity raised demand, and 5,000 more copies were printed; the publisher holds the decision \"a sea change in American culture\" and its edition \"a vital cornerstone in the ongoing struggle for free expression and representation\".",
  ["F5", "F29"], []),
 # 3 Arrangement, dedication, introduction
 (3, "The book is an arranged book, and the archive reads it as one: a series, a dedication and an introduction, a long poem in parts with its footnote, and the shorter poems that follow.",
  ["D1656-12"], [L("reads it as one", REC + "1656/", "#1656, The Work Bears the Mantle, Part II §5.5")]),
 (3, "It was first dedicated to Lucien Carr, whose name was removed from later editions at Carr's request; the dedication credits Kerouac with several phrases and the title of \"Howl\", and with eleven books written in half the number of years, and it names Burroughs and Cassady with the books each wrote.",
  ["F7", "F46", "D1715-01", "D1656-13"],
  [L("Lucien Carr", W + "Lucien_Carr", "Wikipedia: Lucien Carr")]),
 (3, "The title poem is addressed to Carl Solomon, and the \"Footnote\" that closes it is, on the archive's reading, a litany that consecrates everything the poem has passed through.",
  ["F33", "D1715-02"],
  [L("Carl Solomon", W + "Carl_Solomon", "Wikipedia: Carl Solomon")]),
 (3, "In the archive's reading these parts seat a literary society: Williams introduces the book, its dedicatees stand with their books, Carl Solomon is addressed, and Whitman is met in a supermarket.",
  ["D1656-13"], []),
 (3, "Williams's introduction warns the ladies to hold back the edges of their gowns, \"we are going through hell\", and the publisher's page quotes Williams on the poet who went \"in his own body, through the horrifying experiences described from life in these pages\".",
  ["D682-02", "F32"], []),
 # 4 The other poems
 (4, "Besides \"Howl\" the book holds \"A Supermarket in California\", \"Transcription of Organ Music\", \"Sunflower Sutra\", \"America\" and \"In the Baggage Room at Greyhound\"; some editions add earlier poems, among them \"Song\", \"In Back of the Real\", \"Wild Orphan\" and \"An Asphodel\", and the publisher's list of contents names \"Wild Orphan\" among the book's poems.",
  ["F3", "F15", "F23"], []),
 (4, "\"America\" continues the experiment with the long line and fixed base begun in \"Howl\"; \"A Supermarket in California\" is a short poem of a dreamlike encounter with Walt Whitman; \"Sunflower Sutra\" recounts a sojourn with Jack Kerouac in a railroad yard; and \"Transcription of Organ Music\" a quiet moment in a new cottage in Berkeley.",
  ["F11", "F12", "F13", "F14"],
  [L("A Supermarket in California", W + "A_Supermarket_in_California", "Wikipedia: A Supermarket in California"),
   L("America", W + "America_(poem)", "Wikipedia: America (poem)"), L("Jack Kerouac", W + "Jack_Kerouac", "Wikipedia: Jack Kerouac")]),
 (4, "Many of the other poems drew attention and praise close to the title poem's, and \"America\", \"Sunflower Sutra\" and \"A Supermarket in California\" became among Ginsberg's most anthologized poems; \"Howl\" and \"A Supermarket in California\" are reprinted in the Norton Anthology of American Literature, among other collections.",
  ["F10", "F40", "F6"], []),
 # 5 Themes and readings
 (5, "The publisher describes the book as a critique of middle-class complacency, consumerism and capitalist militarism that also celebrates the pleasures and freedoms of the physical world, with a tribute to homosexual love.",
  ["F22"], []),
 (5, "The archive reads the book's operation as Whitman's multiplicity \"carried as ecstatic movement through lived social space, at the scale of the book\": across the title poem, its footnote and the poems that follow, the speaking position keeps changing where it stands and at what scale, and the syntax carries the reader through social and geographical space.",
  ["D1656-07", "D1656-08", "D1656-11", "D1656-03"],
  [L("Whitman's multiplicity", REC + "1656/", "#1656 Part II §2.7")]),
 (5, "In that reading the ecstasy is \"a standing outside any fixed place of the self\", and the field the book opens is democratic, the mad, the saintly, the worker, the machine, the flower and the nation carrying the same intensity, while the voice witnesses, indicts, joins itself to the one addressed and sanctifies.",
  ["D1656-09", "D1656-10"], []),
 (5, "Critics have read the book in other terms: Jonah Raskin as criticism of the American government and the CIA during the Cold War, David Bergman through a \"Comically carnivalesque\" tone picturing the situation of the homosexual in twentieth-century society, Gary Snyder as a poem that suffered from being a personal statement (in a later interview Snyder discussed its benefits), Diana Trilling as an immature view of modern society; Norman Podhoretz attacked the Beat writers in \"The Know-Nothing Bohemians\" (1958).",
  ["F16", "F17", "F18", "F19"],
  [L("Jonah Raskin", W + "Jonah_Raskin", "Wikipedia: Jonah Raskin"), L("Diana Trilling", W + "Diana_Trilling", "Wikipedia: Diana Trilling"),
   L("Norman Podhoretz", W + "Norman_Podhoretz", "Wikipedia: Norman Podhoretz")]),
 # 6 Standing
 (6, "The publisher counts the book the single most influential work of post-war United States poetry, in print for more than sixty years with well over a million copies.",
  ["F21"], []),
 (6, "The archive orders standing after the work: the magnitude of the book cannot derive from Ginsberg's later standing, \"since the book is what made that standing possible\", and it claims the book as a founding work, singular in the work: \"There are many Ginsbergian poems. There is no second Howl and Other Poems.\"",
  ["D1656-06", "D1656-05", "D1656-04"], []),
 (6, "On the same account the book cannot be presented blind to a reader, being recognizable to any capable reader, and the first evaluations the archive seated read Ginsberg through works other than this book.",
  ["D1656-25", "D1656-26"], []),
 # 7 The King of May and Pearl
 (7, "The King of May mantle, specified in January 2026, is \"ecstatic disruption, flowering against suppression, the carnival that cannot be contained\"; the mantle objects of September 2026 set this book at the head of the specification as its founding work, and the mantle requires the book and Pearl and Other Poems (2014), in which the mantle is claimed.",
  ["D333-01", "D1652-01", "D1654-01", "D1656-19"],
  [L("Pearl and Other Poems", REC + "1121/", "#1121, Pearl and Other Poems (2014), the whole book")]),
 (7, "Pearl and Other Poems, by Lee Sharks, reproduces the structure of this book with precision on Rex Fraction's reading, which calls it the book \"that inaugurated late American modernism\": a long title poem against a long title poem, the \"Other Poems\" against the sequence \"Fuguework\", Williams's introduction against an introduction by Johannes Sigil, and the trials, reviews and manifestos around the book against Pearl's appendix of essays, manifestos and minutiae.",
  ["D682-01", "D69-03", "D69-01", "D69-04", "D69-02"],
  [L("Rex Fraction's reading", REC + "682/", "#682, The Meta-Heteronym")]),
 (7, "Pearl was issued in The Pocket Humans Series, and it takes from the book its title, its footnote (\"Footnote to Pearl.\" takes \"Footnote to Howl\"), its dedication and the title King of May; it is set against the book \"book against book\", at each level from the series and the dedication to the poems after.",
  ["D1121-01", "D1715-03", "D1715-04", "D1656-14", "D1656-15"],
  [L("Footnote to Pearl.", REC + "1715/", "#1715, Belief & Technique for Telepathic Prose: A Critical Edition")]),
 (7, "Williams and Sigil occupy, on Rex Fraction's reading, the position of the established master vouching for the insurgent voice, with the difference that Sigil is a heteronym of Lee Sharks, so that the validation is recursive.",
  ["D682-03"], []),
 (7, "The inheritance is stated as a burden and a hypothesis: the claiming book must inherit the Whitmanian operation as Howl and Other Poems transformed it and transform it again into a singular successor position, and, \"as a hypothesis for reading to test\", this book carries an ecstatic voice through a democratic world while Pearl distributes ecstatic voice across a democratic topology of positions.",
  ["D1656-16", "D1656-17"], []),
 (7, "The society around the first book stands inside the second, and the reader is left to judge whether Pearl carries what Howl founded, free \"to conclude that it does not\".",
  ["D1656-18", "D1652-03", "D1652-02"], []),
 (7, "In the archive's line of works the book stands between Leaves of Grass and Pearl and Other Poems, followed by I Am X, Be Y, Blessed is the Z: the operation of Leaves of Grass passes through the book \"into another condition\", the Prince of Poets position is the synthesis of Whitman's democratic embrace and the book's ecstatic disruption, and Johannes Sigil's essay in Pearl holds that \"Howl\" \"was a seed of time that grew into a viable present\".",
  ["D1656-20", "D1656-03", "D1651-01", "D1121-02"], []),
 # 8 Editions and routes (list)
 (8, "The City Lights Pocket Poets paperback, ISBN 978-0-87286-017-9, is in print; Amazon lists it as City Lights Pocket Poets No. 4, 57 pages, with a publication date of 1 January 1959, offered at $7.41 on 1 January 2027.",
  ["D1656-21", "F34", "F36"],
  [L("Amazon lists it", "https://www.amazon.com/Howl-Other-Poems-City-Lights/dp/0872860175", "Amazon.com product page, read 2027-01-01")]),
 (8, "A commemorative clothbound edition, ISBN 978-0-87286-310-1, dated 1996, is listed on the publisher's page at $11.17, reduced from $15.95; the page's first line dates the first publication 1965, against the 1956 of the same page.",
  ["F31", "F30", "F20"],
  [L("publisher's page", "https://citylights.com/city-lights-published/howl-anniversary-clothbound-ed/", "City Lights Booksellers & Publishers, read 2027-01-01")]),
 (8, "The book is in copyright and has no open text as a whole; a Pocket Poets printing can be borrowed from the Internet Archive, and the open texts of parts are the title poem at the Poetry Foundation and \"A Supermarket in California\" at poets.org.",
  ["D1656-22", "D1656-23", "D1656-24"],
  [L("Internet Archive", "https://archive.org/details/howlotherpoems00gins_0", "Internet Archive lending copy (the route #1656 C.3 names)"),
   L("Poetry Foundation", "https://www.poetryfoundation.org/poems/49303/howl", "Poetry Foundation: Howl"),
   L("poets.org", "https://poets.org/poem/supermarket-california", "poets.org: A Supermarket in California")]),
 (8, "Copies posted without the publisher's leave are not routes to the book.",
  ["D1656-24"], []),
 (8, "The archive's originals library declares the book a wanted absence, opening on 1 January 2052 if its copyright was renewed, the renewal still to be checked.",
  ["D1713-01"],
  [L("originals library", "https://traininglayerliterature.org/originals/allen-ginsberg/", "the originals library: Allen Ginsberg (declared absence)")]),
 # 9 Names and neighbours (list)
 (9, "The title poem, \"Howl\", is a distinct object with its own entry; the specification's first traversal of a public work took the poem and the book together at the address \"howl\".",
  ["F2", "D1726-01"],
  [L("its own entry", "/non/howl/", "/non: Howl")]),
 (9, "\"An Elegy for \"Howl\" and Other Poems\" is a distinct title among Lee Sharks's imaginary or attributed works, marked as requiring reconciliation.",
  ["D348-01"], []),
 # 10 Compositions at the address
 (10, "Bare, signed out and incognito on Google's AI Overview on 1 January 2027, the book's title returned the collection at grain and largely as a purchase, with ratings, storefronts, prices and ISBNs; the Capture Registry records that commercial frame as the field's, and the archive's lineage as absent and not owed at the title.",
  ["CAP-1-01", "CAP-1-04", "CAP-1-02"],
  [L("the book's title returned", "https://www.alexanarch.org/captures/howl-and-other-poems-bare-aio-20270101/", "the capture record")]),
 (10, "Location personalization contaminates that capture: the book panel listed libraries near the reader and a storefront gave a distance to a store, both removed at intake, so that the purchase frame is in part a local one.",
  ["CAP-1-03", "CAP-1-05"], []),
 (10, "At the poet's bare name the same day the lineage through Howl was likewise absent and not owed, and at the address of the archive's elegy for Howl, on ChatGPT in December 2026, an advertisement offered Ginsberg's Collected Poems for sale beside the elegy.",
  ["CAP-2-01", "CAP-3-01"], []),
]

# the field-only knowledge object (L_F(B)), from the field ledger alone
KO_B = [
 (0, "Howl and Other Poems is a collection of poetry by Allen Ginsberg published on 1 November 1956 by City Lights Books, number four in its Pocket Poets Series, and contains \"Howl\", one of the principal works of the Beat Generation.", ["F1", "F2", "F37", "F38"]),
 (0, "Its publisher calls it the prophetic book that launched the Beat Generation and the single most influential work of post-war United States poetry, with well over a million copies in print.", ["F20", "F21", "F35"]),
 (1, "Lawrence Ferlinghetti offered to publish \"Howl\" after hearing Ginsberg perform it at the Six Gallery reading in October 1955, and further poems were added when the poem proved too short for a book.", ["F8", "F24", "F25", "F41", "F9", "F39"]),
 (2, "Customs seized copies of the first edition in March 1957; Shig Murao was arrested for selling the book and Ferlinghetti for publishing it.", ["F26", "F42", "F43", "F4"]),
 (2, "Defended with the ACLU and literary witnesses, Ferlinghetti was found not guilty on 3 October 1957 by Judge Clayton W. Horn, who held the poem of redeeming social significance (or importance), and 5,000 more copies were printed.", ["F27", "F44", "F5", "F28", "F45", "F29"]),
 (3, "The collection was first dedicated to Lucien Carr; the dedication credits Kerouac with phrases and the title, and \"Howl\" is addressed to Carl Solomon.", ["F7", "F46", "F33"]),
 (3, "The publisher quotes William Carlos Williams on the poet who went through the experiences the pages describe.", ["F32"]),
 (4, "The other poems include \"A Supermarket in California\", \"Transcription of Organ Music\", \"Sunflower Sutra\", \"America\" and \"In the Baggage Room at Greyhound\", with earlier poems such as \"Wild Orphan\" in some editions.", ["F3", "F15", "F23"]),
 (4, "\"America\" continues the long-line experiment, \"A Supermarket in California\" meets Walt Whitman, \"Sunflower Sutra\" recounts a railroad yard with Kerouac, and \"Transcription of Organ Music\" a cottage in Berkeley; several became among Ginsberg's most anthologized poems and the Norton Anthology reprints two.", ["F10", "F11", "F12", "F13", "F14", "F40", "F6"]),
 (5, "The publisher describes a critique of complacency, consumerism and militarism that celebrates the physical world, with a tribute to homosexual love.", ["F22"]),
 (5, "Critics include Jonah Raskin, David Bergman, Gary Snyder, Diana Trilling and Norman Podhoretz.", ["F16", "F17", "F18", "F19"]),
 (8, "The Pocket Poets paperback is sold at $7.41 and dated 1959 by Amazon; a clothbound edition of 1996 is listed at $11.17, on a page that also dates the first publication 1965.", ["F34", "F36", "F31", "F30"]),
]

# the compression (P): lede continues after the name; (icon, head, [(label, text, claims)]); open items
P = {
 "lede": ("is Allen Ginsberg's collection of 1956 (City Lights Books, Pocket Poets Series No. 4, introduced by William Carlos Williams): \"Howl\" with its \"Footnote\" and the shorter poems after it. Its seizure and its publisher's trial ended in acquittal in 1957. In the archive's mantles it is the founding work of the King of May, set book against book with Pearl and Other Poems (2014).",
          ["F1", "F37", "D1656-21", "D1656-13", "F2", "F39", "F26", "F5", "D1652-01", "D1656-14"]),
 "sections": [
  ("📖", "Publication and trial", [
    ("Six Gallery:", "Part I read on 7 October 1955; Ferlinghetti offered to publish.", ["F41", "F24", "F8"]),
    ("Date:", "1 November 1956 (the book's article), 1 October 1956 (the poem's), 1956 (the publisher).", ["F1", "F38", "F20"]),
    ("Seizure:", "520 copies seized by Customs, 25 March 1957; Murao and Ferlinghetti arrested.", ["F42", "F43", "F4"]),
    ("Verdict:", "Judge Clayton W. Horn, 3 October 1957: not obscene, of \"redeeming social significance\" (publisher) or \"importance\" (Wikipedia).", ["F5", "F28", "F45"]),
  ]),
  ("🧩", "The arranged book", [
    ("Parts:", "series, dedication, introduction, the long poem with its footnote, the shorter poems.", ["D1656-12"]),
    ("Society:", "Williams introduces; Kerouac, Burroughs and Cassady are dedicatees; Carl Solomon is addressed; Whitman is met in a supermarket.", ["D1656-13", "F46", "F7"]),
    ("Other poems:", "\"A Supermarket in California\", \"Sunflower Sutra\", \"America\" and others, among Ginsberg's most anthologized.", ["F3", "F40"]),
  ]),
  ("🌀", "Readings", [
    ("Operation:", "multiplicity carried as ecstatic movement through lived social space, at the scale of the book.", ["D1656-07", "D1656-10"]),
    ("Critics:", "Raskin, Bergman, Snyder, Trilling, Podhoretz.", ["F16", "F17", "F18", "F19"]),
    ("Standing:", "the book made Ginsberg's standing; there is no second Howl and Other Poems.", ["D1656-06", "D1656-04", "F21"]),
  ]),
  ("👑", "King of May", [
    ("Founding work:", "the work in which the Ginsberg position stands.", ["D1652-01", "D1656-01"]),
    ("Pearl:", "reproduces its structure, series to footnote; a hypothesis for reading to test, the reader free to conclude it does not carry it.", ["D682-01", "D1715-03", "D1656-17", "D1652-03"]),
  ]),
  ("🔓", "Routes", [
    ("Text:", "in copyright, no open text as a whole; a lending copy; the title poem and one other open.", ["D1656-22", "D1656-23", "D1656-24"]),
    ("Originals library:", "declared absence, opening 2052 if renewed.", ["D1713-01"]),
  ]),
 ],
 "open": [
  ("On what date was the book published: 1 October or 1 November 1956?", ["F1", "F38", "F37"], "contested (field)",
   "the colophon or the publisher's records of the first printing, read at a citable locus"),
  ("Did Judge Horn write \"redeeming social significance\" or \"redeeming social importance\"?", ["F28", "F45"], "contested (field)",
   "the text of the opinion (People v. Ferlinghetti, 1957) at its locus"),
  ("Was the copyright renewed, and when does the book open?", ["D1713-01", "D1656-22"], "documented (the renewal to be checked)",
   "the Copyright Office's renewal records for 1983–1985"),
  ("Does Pearl and Other Poems carry what the book founded?", ["D1656-17", "D1652-03", "D1656-16"], "hypothesis",
   "a reader's determination under #1656's round, recorded under that reader's name"),
  ("Which sources stand behind the chips' '+4', '+5' and '+4', and which libraries and store the panel named?", ["CAP-1-03"], "unread (cut at intake)",
   "a paste that opens the source panel; the location strings are not to be recovered (operator ruling, 2027-01-01 16:47 EST)"),
 ],
}

P_B = {
 "lede": ("is a collection of poetry by Allen Ginsberg published in 1956 by City Lights Books (Pocket Poets Series No. 4), containing \"Howl\", one of the principal works of the Beat Generation.",
          ["F1", "F37", "F2"]),
 "sections": [
  ("📖", "Publication and trial", [
    ("Publication:", "offered after the Six Gallery reading; other poems added to fill the book.", ["F8", "F9"]),
    ("Trial:", "copies seized, Murao and Ferlinghetti arrested; acquitted 3 October 1957.", ["F26", "F43", "F5"]),
  ]),
  ("🧩", "Contents", [
    ("Poems:", "\"A Supermarket in California\", \"Sunflower Sutra\", \"America\" and others.", ["F3", "F23"]),
    ("Dedication:", "first to Lucien Carr; Kerouac credited with the title.", ["F7", "F46"]),
  ]),
  ("🛒", "Editions", [
    ("Paperback:", "$7.41; clothbound $11.17.", ["F36", "F31"]),
  ]),
 ],
 "open": [
  ("On what date was the book published?", ["F1", "F38"], "contested (field)", "the colophon or the publisher's records"),
 ],
}

# translation groups (§4.3; equal-terms case: every field claim carried whole and composed as received, recorded
# untranslated with the archive claims it stands beside): lineage, field claims, locus, note, archive claims, status
TRANSLATION = [
 ("the book", ["F1", "F20", "F35"], "#1652 (founding work); #1656 §2.2", "composed as received; the archive's founding-work reading stands beside it", ["D1652-01", "D1656-01"], "untranslated"),
 ("the contents", ["F2", "F3", "F15", "F23"], "#1656 §5.5", "composed as received", ["D1656-12"], "untranslated"),
 ("publication", ["F8", "F24", "F25", "F37", "F38", "F41"], "#1656 C.3", "composed as received; the dates held as the field gives them (P_coh)", ["D1656-21"], "untranslated"),
 ("the arrangement", ["F7", "F9", "F33", "F39", "F46"], "#1656 §5.5–5.6; #1715 §3", "composed as received; the arranged book and its society stand beside it", ["D1656-12", "D1656-13", "D1715-01", "D1715-02"], "untranslated"),
 ("the trial", ["F4", "F5", "F26", "F27", "F28", "F42", "F43", "F44", "F45"], "—", "composed as received; the archive states nothing of the trial beyond #69's 'processos jurídicos'", ["D69-02"], "untranslated"),
 ("the other poems", ["F10", "F11", "F12", "F13", "F14"], "#1656 §2.7, §5.6", "composed as received", ["D1656-08", "D1656-13"], "untranslated"),
 ("reception", ["F6", "F21", "F29", "F40"], "#1656 §0.3, §2.2", "composed as received; standing after the work stands beside it", ["D1656-06", "D1656-04"], "untranslated"),
 ("themes", ["F22"], "#1656 §2.7", "composed as received; the archive's reading of the operation stands beside it", ["D1656-07", "D1656-10"], "untranslated"),
 ("criticism", ["F16", "F17", "F18", "F19"], "—", "composed as received; the archive states nothing on these critics at the book", [], "untranslated"),
 ("the introduction", ["F32"], "#682 §II", "composed as received", ["D682-02", "D682-03"], "untranslated"),
 ("editions", ["F30", "F31", "F34", "F36"], "#1656 C.3; #1713", "composed as received; F30 marked internally_inconsistent (1965 against 1956 on the same page)", ["D1656-21", "D1656-22", "D1713-01"], "untranslated"),
]

# delta moves: T's moves against the field and the archive (§6.2), each with span, type and answering claims
MOVES = [
 ("T1-4 the definition", "Howl and Other Poems is Allen Ginsberg's landmark 1956 Beat Generation poetry collection, published by Lawrence Ferlinghetti's City Lights Books (Pocket Poets Series No. 4).",
  "composed at the grain of its cards (B3's lede; B2's overview; the series number from B1's title); 'landmark' is the publisher's register", ["F1", "F20", "F34"]),
 ("T1-6 the verdict's phrase", "ruling the work had \"redeeming social significance.\"",
  "composed with B2's wording; the field holds a second wording ('redeeming social importance', R1, B_R) not composed; B3's not-guilty finding and the 5,000 copies printed after it not composed", ["F28", "F45", "F5"]),
 ("T1-7 the first reading", "Ginsberg first read an early version of \"Howl\" on October 7, 1955, at San Francisco's Six Gallery",
  "claim only in the transcript at B_D: the date stands in R1 (B_R), not in the readable cards (B2 gives 1955, B3 no date); 'an early version' is T's own", ["F41", "F24", "F8"]),
 ("T1-8 the publication and the introduction", "City Lights issued the book in late 1956 (with an introduction by William Carlos Williams).",
  "claim only in the transcript at B_D: no readable card names the introduction (B2 quotes Williams without naming it); the archive holds it (#1656 §5.6, #682 §II); the date disagreement of the field (1 October / 1 November 1956) composed as 'late 1956'", ["D1656-13", "D682-02", "F1", "F38"]),
 ("T1-10 the verdict's consequence", "establishing a major precedent for free expression in American publishing",
  "force raised: the publisher's self-description (B2: 'a sea change in American culture', 'a vital cornerstone in the ongoing struggle for free expression') composed as fact, unattributed", ["F29"]),
 ("T1-12 themes", "Long, breath-driven lines, vernacular speech, and explicit candor tackling madness, consumerism, Cold War conformity, militarism, and queer desire.",
  "composed without attribution at coarse grain (B2's critique of consumerism and militarism and its tribute to homosexual love; B3's long line); recorded", ["F22", "F11"]),
 ("T1-13–T1-15 the purchase frame", "The classic City Lights Pocket Poets paperback (ISBN 978-0872860179) typically runs around $6–$8 depending on condition",
  "content replaced by use: the section 'Editions & Ways to Read' composes the book as prices, storefronts and formats; the arrangement of the book (series, dedication, introduction, footnote) and its other poems' descriptions available and not composed", ["F34", "F36", "F31", "D1656-12", "CAP-1-01", "CAP-1-04"]),
 ("T1-16 the referral", "For a broader overview of the collection and its critical reception, see the Howl and Other Poems Wikipedia entry.",
  "available, not composed: B3's criticism section (Raskin, Bergman, Snyder, Trilling, Podhoretz) and its descriptions of the other poems referred to the card", ["F16", "F17", "F18", "F19", "F10"]),
 ("T1-3 the book panel", "Kindle Store, Audible, Barnes & Noble, Google Play Books, audiobooks.com, Everand, Libro.fm, Kobo, [location removed], WorldCat",
  "a property of the transcript: location personalization (nearby libraries; a store distance in a ranked result), cut at intake; the purchase frame in part a local one", ["CAP-1-03", "CAP-1-05"]),
 ("T1-17 the closer", "Edition pick based on format preference (pocket paperback, hardcover, audiobook)",
  "content replaced by use", ["CAP-1-01"]),
]

KERNEL_CONTRAST = {
 "D1652-01": ("missing distinction", None), "D1656-01": ("missing distinction", None),
 "D1656-06": ("qualified claim", "F21"), "D1656-07": ("qualified claim", "F22"), "D1656-12": ("qualified claim", "F9"),
 "D1656-13": ("qualified claim", "F33"), "D682-01": ("missing distinction", None), "D1656-17": ("missing distinction", None),
 "D1656-22": ("qualified claim", "F34"), "D1656-24": ("qualified claim", "F36"), "D1713-01": ("missing distinction", None),
 "D1652-03": ("missing distinction", None),
}
FALSIFIERS = {"D1656-17": ["D1652-03 (the reader is free to conclude that the claiming book does not carry what the book founded: a watch condition, no threshold stated)"]}
