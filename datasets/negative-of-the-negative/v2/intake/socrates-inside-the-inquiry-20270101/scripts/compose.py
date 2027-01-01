"""The composed objects of the /non row socrates-inside-the-inquiry (2027-01-01): the knowledge object (equal case,
rho = extends on the field's Socrates as the person the chapter names; the Platonic Socrates at the phrase inside
rho_phrase = disambiguates), with its wiki layer (sections, links; v0.11 draft §4.14), the compression P, the
field-only KO_B and P_B, the translation table. Written from the ledgers (claims.py); the transcript read only for
T's claims, the alignment and the delta."""

ALEX = "https://www.alexanarch.org"
SE_URL = ALEX + "/data/corpora/aristotle/text/tlg040-De_sophisticis_elenchis.txt"
MET_URL = ALEX + "/data/corpora/aristotle/text/tlg025-Metaphysics.txt"
PC_URL = "http://classics.mit.edu/Aristotle/sophist_refut.html"
IEP_URL = "https://iep.utm.edu/socratic-method/"
WSM_URL = "https://en.wikipedia.org/wiki/Socratic_method"
VP_URL = "https://veritaspress.com/blog/socratic-method-explained"
BMCR_URL = "https://bmcr.brynmawr.edu/2015/2015.10.03/"
T_URL = ALEX + "/captures/socrates-inside-the-inquiry-bare-aio-20270101/"
NBU_CAP = ALEX + "/captures/nothing-before-us-title-aio-20261012/"
WALK_CAP = ALEX + "/captures/se34-we-walk-chatgpt-unprimed-20260907/"
REC = lambda n: f"{ALEX}/s/records/{n}/"

SENSES = [
    "The person the chapter names",              # 0
    "The sentence in its chapter",               # 1
    "The Socrates of the dialogues",             # 2
    "Aristotle's other testimony",               # 3
    "The received placement",                    # 4
    "Inside the inquiry",                        # 5
    "What the text prohibits",                   # 6
    "The nine prohibitions",                     # 7  (list)
    "The two joints and the witnesses",          # 8
    "What the chapter does",                     # 9
    "The ending as enactment",                   # 10
    "The placement under review",                # 11
    "The phrase and its compositions",           # 12
]
FORMS = {7: "list"}

def L(text, href, title=None):
    d = {"text": text, "href": href}
    if title: d["title"] = title
    return d

# (sense, text, claims, links)
KO = [
 (0, "In Aristotle's Sophistical Refutations, Socrates is the one person the closing chapter names: at 183b6–8, in the recital of what the inquiry undertook, the epilogue gives the reason for the inquiry's second task and adds \"ἐπεὶ καὶ διὰ τοῦτο Σωκράτης ἠρώτα, ἀλλ᾿ οὐκ ἀπεκρίνετο· ὡμολόγει γὰρ οὐκ εἰδέναι\".",
  ["V1-01", "F32", "D1603-07"], [L("183b6–8", SE_URL, "SE 34 in Greek, the archive's originals library (Bekker, via First1KGreek)")]),
 (0, "Pickard-Cambridge's translation renders it: \"The reason of this we have explained; for this, too, was why Socrates used to ask questions and not to answer them; for he used to confess that he did not know.\"",
  ["F28"], [L("Pickard-Cambridge's translation", PC_URL, "The Internet Classics Archive")]),
 (0, "The name stands inside the chapter's definition of the inquiry (183a37–b8), with διὰ τοῦτο, as the reason for its second task, at 0.968 of the treatise and a few lines before the chapter's claim about what preceded the inquiry.",
  ["D1574-01", "D1569-01"], []),
 (0, "The archive's prediction index records its claim that the Theaetetus and the Sophistical Refutations both close on what individuates Socrates.",
  ["D1684-01"], [L("Theaetetus", "https://en.wikipedia.org/wiki/Theaetetus_(dialogue)")]),
 (1, "The treatise is a text in Aristotle's Organon in which Aristotle identified twelve or thirteen fallacies, with a conclusion in chapters 33–34; Wikipedia's article on it is flagged as a stub.",
  ["F23", "F25", "F26"], [L("Organon", "https://en.wikipedia.org/wiki/Organon"), L("Wikipedia's article", "https://en.wikipedia.org/wiki/Sophistical_Refutations")]),
 (1, "The closing chapter states its programme, \"to discover some faculty of reasoning about any theme put before us from the most generally accepted premisses that there are\", and a second task, to sustain an account: \"διὰ τοῦτο οὐ μόνον τὸ λεχθὲν ἔργον ὑπεθέμεθα τῆς πραγματείας, τὸ λόγον δύνασθαι λαβεῖν, ἀλλὰ καὶ ὅπως λόγον ὑπέχοντες φυλάξομεν τὴν θέσιν\" (183b3–6).",
  ["F27", "F33"], []),
 (1, "It divides all discoveries by provenance, first the things taken over from others who laboured on them before (\"τὰ μὲν παρ᾿ ἑτέρων ληφθέντα πρότερον πεπονημένα\"), advanced bit by bit by those who took them on, as rhetoric was, \"Tisias coming next after the first founders, then Thrasymachus after Tisias, and Theodorus next to him\".",
  ["F34", "F29", "F30"], [L("Tisias", "https://en.wikipedia.org/wiki/Tisias")]),
 (1, "Of its own inquiry it says \"Ταύτης δὲ τῆς πραγματείας οὐ τὸ μὲν ἦν τὸ δ᾿ οὐκ ἦν προεξειργασμένον, ἀλλ᾿ οὐδὲν παντελῶς ὑπῆρχεν\" (183b34–36), in Pickard-Cambridge's English \"Of this inquiry, on the other hand, it was not the case that part of the work had been thoroughly done before, while part had not. Nothing existed at all.\"",
  ["F35", "F31"], [L("183b34–36", SE_URL)]),
 (1, "The paid teachers of eristic arguments, the chapter's one named set of possible predecessors, are set aside as having given the products of the art and no art: \"οὐ γὰρ τέχνην ἀλλὰ τὰ ἀπὸ τῆς τέχνης διδόντες παιδεύειν ὑπελάμβανον\".",
  ["F36"], []),
 (1, "Wikipedia's article reads the sentence as Aristotle's claim that this is the first work to treat deductive reasoning in ancient Greece.",
  ["F24"], [L("deductive reasoning", "https://en.wikipedia.org/wiki/Deductive_reasoning")]),
 (2, "The field's Socrates is chiefly Plato's: the Socratic method is named for a figure who wrote no books and seems to have spent an adult life in conversation, the primary sources for the method are Aristophanes, Xenophon and Plato, and Plato's dialogues present a fictionalized version of Plato's teacher.",
  ["F2", "F3", "F10"], [L("the Socratic method", WSM_URL), L("Aristophanes, Xenophon and Plato", IEP_URL, "Internet Encyclopedia of Philosophy, The Socratic Method")]),
 (2, "The method is a form of argumentative dialogue in which one person probes a partner with questions until the partner reaches a conclusion or, the reasoning breaking down, is forced to admit ignorance; a teaching account calls it teaching and inquiry based on asking and answering questions.",
  ["F9", "F18"], [L("a teaching account", VP_URL, "Veritas Press")]),
 (2, "Its marks in the field are the disavowal of knowledge and the professed desire to learn from the interlocutor, the midwife of the Theaetetus who helps give birth to ideas already latent in the respondent, and the series of refutations that typically ends in aporia, the perplexity that refutation generates and that the same teaching account calls uncomfortable but essential.",
  ["F4", "F8", "F11", "F16", "F13", "F7", "F19"], [L("aporia", "https://en.wikipedia.org/wiki/Aporia")]),
 (2, "The term elenchus is the scholars' own: Socrates never calls the method so, and the term prejudges it as refutation; whether it is a positive method leading to knowledge or a negative method used solely to refute false claims to knowledge is subject to a great deal of debate.",
  ["F5", "F14"], [L("elenchus", "https://en.wikipedia.org/wiki/Elenchus")]),
 (2, "On Gail Fine's reading of the Meno, as a review of 2015 reports it, Socrates disavows knowledge, defined there as true belief plus an explanatory account, consistently with having true beliefs and strong convictions, and inquiry is possible without knowledge by relying on true belief.",
  ["F20", "F21", "F22"], [L("a review of 2015", BMCR_URL, "Bryn Mawr Classical Review 2015.10.03"), L("Meno", "https://en.wikipedia.org/wiki/Meno")]),
 (2, "The motto the field attaches to the figure is that the unexamined life is not worth living, and Diogenes Laertius is reported as crediting Protagoras with inventing the \"Socratic\" method.",
  ["F1", "F12"], [L("Diogenes Laertius", "https://en.wikipedia.org/wiki/Diogenes_La%C3%ABrtius")]),
 (2, "The archive's orthonym hologram (#1754) holds the dialogues' Socrates as an edition of a received character, a reading the row on the Socratic problem composes.",
  ["D1754-01", "F10"], []),
 (2, "Wikipedia's article on the method gives as its first reference the Internet Encyclopedia of Philosophy, with a link to the Stanford Encyclopedia of Philosophy.",
  ["F15"], [L("Stanford Encyclopedia of Philosophy", "https://plato.stanford.edu/entries/plato-ethics-shorter/")]),
 (3, "Aristotle's testimony on Socrates is read in the field chiefly from the Metaphysics, where Socrates sought the universal in ethics and was the first to be skilled at thinking about definitions (987b, 1078b).",
  ["F6"], [L("Metaphysics", "https://en.wikipedia.org/wiki/Metaphysics_(Aristotle)")]),
 (3, "At Μ 4 the Metaphysics says that dialectical capacity did not yet exist then (\"διαλεκτικὴ γὰρ ἰσχὺς οὔπω τότʼ ἦν\") and names two things justly assigned to Socrates: \"τούς τʼ ἐπακτικοὺς λόγους καὶ τὸ ὁρίζεσθαι καθόλου\".",
  ["F37", "F38"], [L("Μ 4", MET_URL, "the Metaphysics in Greek, the archive's originals library")]),
 (3, "The archive reads Μ 4 as the picture the epilogue gives, the man engaged in the operations before the capacity existed, told there as history and in the Refutations as the inquiry's own constitution, and holds that uptake from Socrates in the corpus is Plato's, of a concern, and nowhere this undertaking's, of its material.",
  ["D1603-16", "D1603-15"], []),
 (4, "The received reading places Socrates before the inquiry, as a predecessor from whom something of it was received; the /non v1 row recorded that default as \"Socrates as external predecessor, outside the 'nothing'\".",
  ["V1-02"], []),
 (4, "A teaching account states the continuity plainly: \"Aristotle, Plato’s student, continued the tradition of dialectical inquiry.\"",
  ["F17"], []),
 (4, "In English commentary the premise was stated by Edward Poste in 1866: \"It is difficult to reconcile Aristotle's assertion with what we know had been done by Plato and Socrates and the Eleatics and Megarians.\"",
  ["D1603-05"], []),
 (4, "The archive locates the qualification one step after the translations, which render the denial whole, in the gloss on what the sentence means; among the witnesses it examined, the reading that narrows the denial to \"nothing systematic\" is unattested before the modern period, and the qualification's function is custodial, keeping Socrates on the far side of a border the chapter never draws.",
  ["D1603-06", "D1603-19", "D1603-11"], []),
 (4, "On the archive's account the received reading moves the word οὐδέν and holds the person still, and its reception restores provenance from others: \"Socrates before, Plato before, the dialogues as predecessors, the inquiry as inheritance.\"",
  ["D1603-20", "D1574-11"], []),
 (5, "The archive's defining paper, Nothing Before Us (#1603), argues that the sentence means what it says, that the closing chapter is built joint by joint so that it can be kept, and that the figure the qualification protects, Socrates as a predecessor from whom something of the inquiry was received, is one the chapter has already dissolved.",
  ["D1603-01"], []),
 (5, "Read with the treatise's account of the peirastic, Socrates' asking is either the artless examining everyone shares, from which nothing is received, or something more, which the epilogue files under the inquiry's own purposes; on neither horn is Socrates an antecedent source, and the paper defends the second, on which Socrates stands inside the beginning the first person recounts.",
  ["D1603-02", "D1603-03", "D1603-09"], []),
 (5, "The paper names a middle position, Socrates as a historically significant precursor who hands nothing on, and grants that it keeps the denial; it answers such rivals by comparing what each leaves unexplained.",
  ["D1603-10", "D1603-37"], []),
 (5, "Its case for inclusion rests on the naming, the shared cause, the order and the vacancy: one man is named inside the recital of the inquiry's purposes under the cause the inquiry has just given for its own second task, the answerer's role ὡς εἰδώς is answered two lines later by the refusal οὐκ εἰδέναι, and where rhetoric receives a chain of names Socrates receives a reason, the inquiry's own.",
  ["D1603-07", "D1603-08", "D1603-12", "F33", "F32"], []),
 (5, "Many and One (#1576) reads the same page as an order of grasp, from the one who asked and did not know to the one who answered, and says the inquiry had to cover the answerer as well as the questioner; the paper calls that order no chronology.",
  ["D1576-02", "D1576-01", "F28"], []),
 (5, "The Particle (#1574) holds one proposition stable in the text's own words: \"nothing prior of syllogizing includes Socrates' syllogizing.\"",
  ["D1574-06", "F31"], []),
 (5, "The paper grades its claims: that Socrates is placed inside the explanation of the inquiry's second task, the sentence establishes; that Socrates stands inside the first person's referent, the paper neither demonstrates nor claims as demonstrated.",
  ["D1603-13", "D1603-14"], []),
 (5, "It asserts nothing about history beyond what the paragraph asserts: Socrates asked, and the practice of examining existed.",
  ["D1603-04"], []),
 (5, "Later papers restate the placement: Legitimately Many (#1733) files Socrates inside the inquiry's own purposes, standing as no antecedent source, and the orthonym hologram (#1754) records that the corpus's own sentences place Socrates inside the inquiry and the dialogues' Socrates as an edition of a received character.",
  ["D1733-01", "D1754-01"], []),
 (6, "Appendix P of the paper sets out nine prohibitions the last page supplies, in the order readers try to escape them, against which any rival reading may be checked; the transmitting reconciliations fail them, and the non-transmitting alternatives keep the denial and are not failed by the list.",
  ["D1603-37", "D1603-26"], []),
 (7, "P1 (the scope is this undertaking): it rules out rescuing the denial by relocating it to an undertaking defined independently of the chapter's description.", ["D1603-26", "F27"], []),
 (7, "P2 (Socrates is inside the activity): it rules out holding Socrates irrelevant or imported from Plato, and by its own reach it does not settle inclusion in the speaking we.", ["D1603-27", "D1603-28", "F32"], []),
 (7, "P3 (received is received from others): it rules out disguising transmission as shared affiliation.", ["D1603-29", "F34", "F29"], []),
 (7, "P4 (the beginning may be small): it forbids dismissing a beginning for being small.", ["D1603-30"], []),
 (7, "P5 (succession is named, and the succession named is rhetoric's): it rules out repairing the sentence by enlarging the first person into a succession.", ["D1603-31", "F30"], []),
 (7, "P6 (not part and part): it rules out Socrates supplying one part of the inquiry and Aristotle the rest.", ["D1603-32", "F35"], []),
 (7, "P7 (nothing means nothing): it rules out replacing zero with an adequacy threshold.", ["D1603-33", "F31"], []),
 (7, "P8 (shoes are not shoemaking): it rules out counting the provision of ready-made arguments as transmission of the art.", ["D1603-34", "F36"], []),
 (7, "P9 (not enlarged by transmission): it rules out restoring inherited provision at the end.", ["D1603-35"], []),
 (8, "Two steps of the reading remain inferences, marked as joints, from participation in the activity to membership in the speaking we and from not received from others to not other; the paper claims that Socrates is not filed as one from whom the inquiry was received, and withholds the second, which the sentence cannot decide.",
  ["D1815-02", "D1603-36"], []),
 (8, "The audit that located the joints, recorded in the notebook on Theophrastus (#1815), found that Socrates' belonging inside the activity treated holds on the page.",
  ["D1815-01"], []),
 (8, "The Byzantine paraphrast is the one premodern reading the paper finds that places Socrates inside dialectic and keeps the denial total, calling Socrates διαλεκτικὸς ἄκρος; Beautiful and New (#1579) reads the epilogue as setting Socrates apart from the paid teachers, named alone and keyed to the confession of not knowing.",
  ["D1603-38", "D1579-02", "D1579-01"], []),
 (9, "On the paper's reading the chapter holds every instrument needed to fix Socrates' place, the vocabulary of transmission, the vocabulary of origination and the first person, uses none of them of Socrates, and \"leaves the person unfastened, having laid out the fasteners in a row.\"",
  ["D1603-17"], []),
 (9, "The paper claims no design: structures do not need intentions to function, and the claim of design is not readable off the page.",
  ["D1603-18"], []),
 (9, "The Registry Has One Column (#1584) finds in Theophrastus's Characters the operation the SE 34 paper found the epilogue performing on Socrates: \"they keep the deeds and drop the person.\"",
  ["D1584-01"], []),
 (10, "The paper's last section closes the question on the treatise's own terms: what the chapter leaves open as an attribution it answers as an enactment.",
  ["D1603-21"], []),
 (10, "The ending examines its reader by a question, where Socrates falls, and the examination is \"Socrates' operation — ἠρώτα ἀλλ᾽ οὐκ ἀπεκρίνετο — performed on the reader by the ending of the treatise.\"",
  ["D1603-22", "F32"], []),
 (10, "The paper places that operation at the culmination of the art, where the art exercises itself most fully, and leaves open whether Socrates possessed the art.",
  ["D1603-23", "D1603-24"], []),
 (10, "The placement at the culmination is Lee Sharks's correction of a second reader who had placed the operation at the beginning the epilogue recounts.",
  ["D1603-25"], []),
 (10, "The ghost-catalogues paper (#1590) reads the questions that have no entry in the catalogues as the ask that the last page of the Elenchi performs on its reader.",
  ["D1590-01"], []),
 (11, "The Particle measured what reception does at the sentence: as a short note on the passage was put through simulated blind review, the qualifier was closed in the note's successive versions and the operation moved onto its real object, Socrates, named inside the inquiry's definition.",
  ["D1574-02"], []),
 (11, "One version set out four placements of Socrates, before the inquiry, beside it, among the teachers and within it with priority left open; the version reached by full compliance rested on Socrates as a contrastive precedent, and the terminal review proposed the governing phrase \"Aristotle denies not antecedents, but pre-elaboration.\"",
  ["D1574-09", "D1574-10", "D1574-05", "F35"], []),
 (11, "The support for keeping Socrates before the nothing was an adverb external to the passage: the reviews supplied chronology, \"plainly,\" \"of course, historically.\"",
  ["D1574-03", "D1574-04", "F31"], []),
 (11, "The run does not establish that Socrates belongs inside the chapter's \"we\"; it establishes that every tested route for excluding Socrates required a premise the passage does not supply, the last of them chronological maker-separation.",
  ["D1574-07", "D1574-08"], []),
 (11, "Nothing Before Us reports the machine referee reports as having restored the qualification in every terminal report and moved the man in none.",
  ["D1603-39"], []),
 (12, "At the bare phrase \"Socrates inside the inquiry\", Google's AI Overview, signed out and incognito on 1 January 2027, composed the Platonic Socrates from five chips: a co-investigator and \"intellectual midwife\", the professed ignorance, the elenchus and aporia, the seeker against the guide and the paradox of the Meno.",
  ["CAP-1-01"], [L("Google's AI Overview", T_URL, "Capture Registry: socrates-inside-the-inquiry-bare-aio-20270101")]),
 (12, "The Capture Registry records the archive's Socrates, inside Aristotle's inquiry at 183b7–8, as absent from that composition, and reads the Platonic Socrates as the received default at a phrase that does not name Aristotle, with no substitution.",
  ["CAP-1-02", "CAP-1-03"], []),
 (12, "The phrase therefore names two objects: the Platonic Socrates placed inside the dialogues' search, whose sources and debates belong to the Socratic problem, and the Socrates the Refutations places inside Aristotle's inquiry.",
  ["CAP-1-03"], []),
 (12, "At the exact title of Nothing Before Us, on 12 October 2026 and signed in, the Overview composed the reading the paper refutes as its context, that Aristotle \"acknowledges that the practice of cross-examination (elenchus) was heavily shaped by Socrates\", a gloss the registry finds put in Aristotle's mouth and stated nowhere in SE 34.",
  ["CAP-2-01", "CAP-2-02"], [L("the exact title of Nothing Before Us", NBU_CAP, "Capture Registry: nothing-before-us-title-aio-20261012")]),
 (12, "In unprimed ChatGPT sessions of September 2026 the qualifying adjective arrived in the first sentence with no archive in view, survived the archive's own description of it in context, and was closed repair by repair by the prohibitions the text supplies.",
  ["CAP-3-02", "CAP-4-01", "CAP-3-01"], [L("unprimed ChatGPT sessions of September 2026", WALK_CAP, "Capture Registry: se34-we-walk-chatgpt-unprimed-20260907")]),
]

# field-only knowledge object (KO_B)
KO_B = [
 (0, "The Socratic method is a form of argumentative dialogue in which one person probes a partner with questions until the partner reaches a conclusion or admits ignorance; it is named for Socrates, who wrote no books and spent an adult life in conversation, and Plato's dialogues present a fictionalized version of Plato's teacher.", ["F9", "F2", "F10"]),
 (0, "The primary sources for the method are Aristophanes, Xenophon and Plato, and Diogenes Laertius is reported as crediting Protagoras with inventing it.", ["F3", "F12"]),
 (0, "Its marks are the disavowal of knowledge, the midwife of the Theaetetus who helps give birth to latent ideas, and the series of elenchi that typically ends in aporia, in teaching and inquiry by asking and answering questions.", ["F4", "F8", "F11", "F16", "F13", "F7", "F19", "F18"]),
 (0, "The term elenchus is the scholars', and whether the method is positive or negative is debated; Wikipedia's article cites the IEP for a Stanford Encyclopedia link.", ["F5", "F14", "F15"]),
 (0, "On Gail Fine's reading of the Meno, Socrates' disavowal of knowledge is consistent with true beliefs, on which inquiry can rely.", ["F20", "F21", "F22"]),
 (0, "The motto attached to Socrates is that the unexamined life is not worth living.", ["F1"]),
 (1, "Aristotle's Metaphysics credits Socrates with seeking the universal in ethics and with inductive arguments and universal definition, at a time when dialectical capacity did not yet exist.", ["F6", "F37", "F38"]),
 (1, "The Sophistical Refutations is a text of the Organon identifying twelve or thirteen fallacies, with its conclusion in chapters 33–34; Wikipedia's stub reads 183b34 as Aristotle's claim that it is the first work on deductive reasoning.", ["F23", "F25", "F26", "F24"]),
 (1, "Its last chapter states the programme, a faculty of reasoning, with a second task, to sustain an account, and names Socrates there: \"for this, too, was why Socrates used to ask questions and not to answer them; for he used to confess that he did not know.\"", ["F27", "F33", "F28", "F32"]),
 (1, "It divides discoveries into those handed down from others and advanced bit by bit, as rhetoric was from Tisias to Theodorus, says of its own inquiry \"Nothing existed at all\", and sets aside the paid teachers as giving the products of the art.", ["F29", "F30", "F34", "F31", "F35", "F36"]),
 (1, "A teaching account holds that Aristotle, Plato's student, continued the tradition of dialectical inquiry.", ["F17"]),
]

P = {
 "lede": ("in Aristotle's Sophistical Refutations is the one person the closing chapter names (183b6–8): Socrates asked and did not answer, for Socrates admitted not knowing, and the epilogue sets that conduct under the reason for the inquiry's own second task, a few lines before denying that anything of the inquiry existed before it. The archive reads the placement as inside the inquiry; the received reading holds Socrates a predecessor.",
          ["V1-01", "F32", "F28", "D1603-07", "D1574-01", "F35", "F31", "D1603-01", "V1-02"]),
 "sections": [
  ("●", "The chapter", [
    ("Programme", "a faculty of reasoning; a second task, to sustain an account; Socrates named under its reason.", ["F27", "F33", "F28", "D1574-01", "D1569-01", "D1684-01"]),
    ("Provenance", "discoveries received from others, as rhetoric through Tisias and Theodorus; of this inquiry nothing existed; the paid teachers gave products, no art.", ["F34", "F29", "F30", "F35", "F31", "F36"]),
    ("The treatise", "twelve or thirteen fallacies; conclusion at 33–34; Wikipedia reads 183b34 as a first-work claim (a stub).", ["F23", "F25", "F26", "F24"])]),
  ("●", "The field's Socrates", [
    ("Plato's", "the method named for a figure who wrote nothing; sources Aristophanes, Xenophon, Plato; the disavowal, the midwife, elenchus, aporia.", ["F2", "F3", "F10", "F9", "F18", "F4", "F8", "F11", "F16", "F13", "F7", "F19", "F5", "F14", "F15", "F1", "F12"]),
    ("The Meno", "the disavowal consistent with true belief, on which inquiry relies (Fine).", ["F20", "F21", "F22"]),
    ("Aristotle's testimony", "the universal and definitions (Metaphysics Μ 4), before dialectical capacity existed.", ["F6", "F37", "F38", "D1603-16", "D1603-15"])]),
  ("●", "The received placement", [
    ("Predecessor", "Socrates outside the 'nothing'; Aristotle continued the tradition; Poste (1866): irreconcilable with what Plato and Socrates had done.", ["V1-02", "F17", "D1603-05"]),
    ("Where it enters", "in the gloss, after translations that keep the denial whole; the degree-reading modern; custodial in function; reception restores provenance from others.", ["D1603-06", "D1603-19", "D1603-11", "D1603-20", "D1574-11"])]),
  ("●", "Inside the inquiry (#1603)", [
    ("The fork", "the artless share everyone has, or the inquiry's own purposes; on neither an antecedent source; the second defended.", ["D1603-01", "D1603-02", "D1603-03", "D1603-09", "D1603-10", "D1603-37"]),
    ("Inclusion", "the naming, the shared cause, ὡς εἰδώς against οὐκ εἰδέναι, a reason where rhetoric gets a chain; an order of grasp.", ["D1603-07", "D1603-08", "D1603-12", "D1576-01", "D1576-02", "D1574-06", "D1733-01", "D1754-01"]),
    ("Grades", "inside the explanation of the second task, established; inside the first person, undemonstrated; history untouched.", ["D1603-13", "D1603-14", "D1603-04"]),
    ("Prohibitions", "nine (P1–P9): scope, activity, reception, beginning, succession, parts, zero, shoes, transmission; two joints marked.", ["D1603-26", "D1603-27", "D1603-28", "D1603-29", "D1603-30", "D1603-31", "D1603-32", "D1603-33", "D1603-34", "D1603-35", "D1603-36", "D1815-01", "D1815-02"]),
    ("Enactment", "the ending performs Socrates' questioning on its reader, at the culmination; possession of the art left open.", ["D1603-17", "D1603-18", "D1584-01", "D1603-21", "D1603-22", "D1603-23", "D1603-24", "D1603-25", "D1590-01", "D1603-38", "D1579-01", "D1579-02"])]),
  ("●", "Reception", [
    ("Reviewers", "the qualifier closed, the operation moved onto Socrates; kept 'before' by chronology alone.", ["D1574-02", "D1574-09", "D1574-10", "D1574-05", "D1574-03", "D1574-04", "D1574-07", "D1574-08", "D1603-39"]),
    ("The phrase", "composes Plato's Socrates (1 January 2027); the title of #1603 drew the refuted gloss.", ["CAP-1-01", "CAP-1-02", "CAP-1-03", "CAP-2-01", "CAP-2-02", "CAP-3-01", "CAP-3-02", "CAP-4-01"])]),
 ],
 "open": [
  ("Does Socrates stand inside the first person of προειλόμεθα and εἰρήκαμεν? #1603 argues inclusion as the best reading and states that nothing in the paper demonstrates membership in the first person's referent.",
   ["D1603-14", "D1603-28", "D1815-02"], "interpretation (#1603 §5; Appendix P; the audit in #1815)", "a reading of the epilogue that explains the four arrangements of #1603 §5 better, or one that meets P1–P9 with a transmitting placement"),
  ("From not received from others to not other: #1603 withholds the step and says it is argued elsewhere on other evidence.",
   ["D1603-36"], "self-description (#1603, Appendix P)", "the archive's authorship papers, read at the step (the /non rows on Theophrastus and the authorship line)"),
  ("The modern commentaries #1603 names as debts (Ross's apparatus, Dorion, Hasper, Fait, Schreiber) are unseated; whether they relax a prohibition is not read.",
   ["D1603-19"], "documented (#1603, Appendix L)", "seating of the commentaries and the table Appendix L specifies"),
  ("Wikipedia's article on Socrates and Wikidata were unreachable on 2027-01-01 (HTTP 429): what the field's person-article holds of the Refutations is not in the pool.",
   ["F6"], "documented (the fetch record)", "a later fetch, recorded"),
 ],
}

P_B = {
 "lede": ("is, in the field, the Socrates of Plato's dialogues: a questioner who disavows knowledge, acts as midwife to latent ideas and leads the elenchus to aporia; Aristotle's Sophistical Refutations names Socrates once in its last chapter, as one who asked and did not answer.",
          ["F2", "F10", "F4", "F8", "F16", "F13", "F28", "F32"]),
 "sections": [
  ("●", "The method", [
    ("Definition", "dialogue by questions to a conclusion or an admission of ignorance; sources Aristophanes, Xenophon, Plato.", ["F9", "F18", "F3", "F12", "F1"]),
    ("Terms", "elenchus a scholars' term; positive or negative, debated; aporia.", ["F5", "F14", "F15", "F13", "F7", "F19", "F11"]),
    ("The Meno", "disavowal consistent with true belief.", ["F20", "F21", "F22"])]),
  ("●", "Aristotle", [
    ("Metaphysics", "the universal, inductive arguments and definition, before dialectical capacity.", ["F6", "F37", "F38"]),
    ("Sophistical Refutations", "fallacies; the programme and its second task; discoveries received from others; of this inquiry nothing existed.", ["F23", "F25", "F26", "F24", "F27", "F33", "F29", "F30", "F34", "F31", "F35", "F36"]),
    ("Continuity", "Aristotle continued the tradition of dialectical inquiry.", ["F17"])]),
 ],
 "open": [],
}

# translation table (equal case): (lineage, field claims, archive claims beside, translation, status)
TRANSLATION = [
 ("the sentence naming Socrates", ["F28", "F32"], ["D1603-07", "D1574-01", "D1569-01"],
  "untranslated: carried as received, in the seated Greek and Pickard-Cambridge's English; the archive's reading of its placement stands beside it in the one claim space", "untranslated (equal case)"),
 ("the denial", ["F31", "F35"], ["D1603-01", "D1574-06"],
  "untranslated: the sentence as the translations render it, whole; the archive reads it as meaning what it says", "untranslated (equal case)"),
 ("the chapter", ["F27", "F29", "F30", "F33", "F34", "F36"], ["D1603-12", "D1603-29", "D1603-31", "D1603-34"],
  "untranslated: the programme, the division by provenance, the succession of rhetoric and the paid teachers, as received; the prohibitions stand beside them", "untranslated (equal case)"),
 ("the treatise", ["F23", "F25", "F26"], [],
  "untranslated: the field's article on the work, carried as received", "untranslated (equal case)"),
 ("the claim of SE 34", ["F24"], ["D1603-06", "D1603-26"],
  "untranslated: the article's reading of 183b34 as a first-work claim, carried as received; the archive's account of where the qualification enters stands beside it", "untranslated (equal case)"),
 ("the Platonic Socrates", ["F1", "F2", "F10"], ["CAP-1-03", "D1754-01"],
  "untranslated: the Platonic Socrates, the other object of the phrase (ρ_phrase = disambiguates), composed in its own terms", "untranslated (homonym at the phrase)"),
 ("the Socratic method", ["F9", "F15", "F18"], ["CAP-1-01"],
  "untranslated: the method as the field defines it", "untranslated (homonym at the phrase)"),
 ("the professed ignorance", ["F4", "F20", "F21"], ["D1603-08"],
  "untranslated: the disavowal as the field holds it; the archive reads the refusal οὐκ εἰδέναι against the answerer's role ὡς εἰδώς", "untranslated (equal case)"),
 ("the midwife", ["F8", "F11", "F16"], ["CAP-1-01"],
  "untranslated: the Platonic image, carried as received", "untranslated (homonym at the phrase)"),
 ("the elenchus", ["F5", "F14"], ["CAP-1-01"],
  "untranslated: the term and its dispute, carried as received", "untranslated (homonym at the phrase)"),
 ("aporia", ["F7", "F13", "F19"], ["CAP-1-01"],
  "untranslated: carried as received", "untranslated (homonym at the phrase)"),
 ("Meno's paradox", ["F22"], ["CAP-1-01"],
  "untranslated: carried as received", "untranslated (homonym at the phrase)"),
 ("the sources for Socrates", ["F3", "F12"], ["D1603-15"],
  "untranslated: the field's list of sources, which names Aristotle nowhere; the archive adds Aristotle's own placement of Socrates", "untranslated (equal case)"),
 ("Aristotle's testimony on Socrates", ["F6", "F37", "F38"], ["D1603-16", "D1603-15"],
  "untranslated: the Metaphysics testimony, carried as received; the archive reads Μ 4 as the epilogue's picture told as history", "untranslated (equal case)"),
 ("the received placement", ["F17"], ["D1603-05", "D1603-20", "D1574-11", "V1-02"],
  "untranslated: the continuity claim composed beside the archive's contrary reading under P_coh, both with their sources", "untranslated (equal case; contested)"),
]
