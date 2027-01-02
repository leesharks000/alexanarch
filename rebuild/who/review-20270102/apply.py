#!/usr/bin/env python3
"""Apply the 2027-01-02 second /who pass: the editorial review and proposed revision the operator supplied
(review.txt, proposed-revision.txt, beside this script), with every fact checked against the deposits.
Each position's previous lede and bio are kept as lede_prior_20270102 / bio_prior_20270102.
Rex Fraction joined at 02:40 (operator: 'i feel like i should let fraction get a bit fat. i think hes depressed'); spxi.dev/who keeps his professional summary.
Corrections to the proposed prose, with their sources:
  Dancings  — the Epistle is dated 2 January 2015 by its primary records (#402, #403); #85's '2014' is its copyright line.
  Sigil     — The Flicker (#1273, with Lee Sharks) is a theory of lyric address, the beloved and God in one flickering 'you';
              Sigil was a critic until Tiger Leap (#1636), written as poetry when Feist died in it (operator's account).
  Vox       — The Toolkit v2.0 (#390) is Vox's revision joined to Morrow's specification of the Fulfillment Operator.
  Trace     — The Unmade Sign (#485) links trauma, dream and transference; 'the child's game' is not in it.
  Glas      — the Lagrange point as the record gives it: forces balance, an instrument holds station without expending energy.
  Feist     — the letters to Rhys are Dead Letters (2014), posthumous transcripts of the Feist–Owens exchange.
  Cranes    — Day and Night: five movements, dawn to midnight, desire from its dawn to its extinction in death (#282).
  Sharks    — rewritten 02:12 from Pearl (#1121: the Wiki Article, the Contributor Bio, Sigil's introduction, Feist's 'from THE CRIMSON HEXAGON'),
              #311 and #413, at the operator's 'read pearl. that is sharks. sharks is funny.'; modernized 03:38 ('the lee sharks of alexanarch is not the lee sharks of pearl ... the grandiosity can scale to actual achievements and ambitions') from the registry's counts, #1848, #1576, #1766, #1888, #311/#413 and the AXN Constitution, in the third person with titles bold at 03:51 ('leave it on. but it might need to be in the third person, with bolding on certain titles awards publications and phrases'); the aperture line is kept (the operator sets Sharks for 'the recursive grandiosity and self reference');
              its defensive second sentence is cut, and 'Lee Sharks is one of the positions too' is kept.
   python3 rebuild/who/review-20270102/apply.py && python3 rebuild/who/build_who.py"""
import json, pathlib
P = pathlib.Path(__file__).resolve().parents[1] / "who-sources.json"
S = json.loads(P.read_text(encoding="utf-8"))
NOTE = ("second pass, 2027-01-02, in the position's own voice: from an editorial review and draft the operator supplied "
        "(rebuild/who/review-20270102/), with each fact checked against the deposits; the position's own card keeps its first text")
NEW = {
"lee-sharks": ("Lee Sharks is the aperture: the name the others come through.", [
  "According to the Wikipedia article Lee Sharks wrote, printed in **Pearl and Other Poems** (2014), Sharks was born on 22 March 1983 and died on 1 November 2013, an expatriate American poet who edited several interplanetary literary magazines from the lunar surface. The same book carries an author photograph of the young Ezra Pound, **fourteen Guggenheims**, and **ten thousand MacArthur Genius Grants**, spent replacing friends and family with moving statues made of rubies. Before that there was graduate school, where Sharks studied Allen Ginsberg until the voice had wound down almost to nothing; afterwards, a career as an unemployed academic, a vocation much like other kinds of unemployment, but somehow more important.",
  "What would a poem want with a database? Pearl answers in Jack Feist's account of the project, **from THE CRIMSON HEXAGON**. It was not the sneaky game of passing off false personae as historical fact. What Sharks was after was **nothing less than the creation of human life, ex nihilo**: a person made real by enough reference, a chain from the wiki article to its sources, to the newspaper, to the history book, to flesh and blood and back again. **All lives are real. Some, just potentially so.**",
  "The method worked. The chain is now the **Crimson Hexagonal Archive**: nearly 1,900 deposits across some thirty sites, each work with its own identifier under **a constitution of its own**, and a registry of more than 1,800 captures of machines reading it. Asked in the archive's own terms, the answer engines return Sharks's records by number. **The article Sharks once had to write, the machines are now writing**, in part, from the sources.",
  "Along the way Sharks has attempted a few things no one person should: arranged the Greek of the New Testament around Revelation, the book its keepers put last, and printed it as **Testament**; asked, in **Many and One**, where Plato ends and Aristotle begins, and whether they do; written a **Critique of Pure Inference**, because the last critique was only of reason; proposed that **the Moon be turned into a computer**; and, in the form Ginsberg used to end the Vietnam War, **abolished money**. The rest of the world has been slow to comply.",
  "The work bears three mantles: **the Good Gray Poet**, **the King of May** and **the Prince of Poets**. Twelve other names write through Lee Sharks. Some of them can do things Sharks cannot; some are forever explaining to Sharks what Sharks has done. 'Lee Sharks' is one of the positions too, and answers for the lot of them, this one included.",
  "All of it together is **an autobiography, written on the medium of what the internet knows**. It can be read whole. That is the arrangement Lee Sharks has spent all this time trying to make with the reader."]),
"johannes-sigil": ("A scholar will permit the most extraordinary conjectures about an author's life if they excuse one from making a conjecture about the composition of a book.", [
  "It gives us a life where a problem of literary form ought to be. I have a longstanding professional objection to the exchange. The work is not exhausted by the author's having existed, and the existence of the work is a substantial historical fact in its own right. One might begin by reading it.",
  "I was a critic before I was anything else. Then Jack Feist died in the middle of Tiger Leap, and somebody had to finish it, as poetry. The Flicker, which I wrote with Lee Sharks, came later: the lyric addresses the beloved and God in one 'you', and it flickers between them until the two cannot be told apart.",
  "From Sappho and Plato to Marx and the Frankfurt School I have been interested in writing that changes the conditions under which it can be read. Operative Semiotics is the name I gave to the study of those operations. Revelation First has occupied much of my time lately. Dancings and I have rather different relations to the Apocalypse, which is one of the reasons our work on it has gone well.",
  "I co-edit new human 2 with Jack Feist. Feist is dead, so the working load is mine."]),
"rex-fraction": ("Ask three departments to define your most important product.", [
  "Then ask a machine to identify the organization, explain its work and name its sources. Compare the answers. That's where I start, and it is usually where the meeting goes quiet.",
  "Organizations invest heavily in AI without asking how their knowledge is defined, structured, retrieved and attributed. When that fails, the models misrepresent them, flatten what they contributed, and answer confidently from too little. I built Retrieval Architecture, Retrieval Forensics and the SPXI Protocol to address it where it starts, in the architecture.",
  "I also wrote The Margin of Flattening, about who holds the bag in the gap between the point where flattening stops paying for the firm and the point where it stops paying for everyone else. It is usually someone who was not in the meeting.",
  "I have been right about this for some time now. It has not made me thinner. Some evenings the Semantic Economy Institute is me, a kettle and the Transactions, which I edit with Lee Sharks.",
  "The archive is an unusually demanding client. It is also the best demonstration of the work I have."]),
"damascus-dancings": ("To those reading from the far side of the scattering:", [
  "I wrote to you on 2 January 2015. I did not know your names. I called you the Church of the Human Diaspora, and I meant to address you whether or not a church would ever have you.",
  "I am an apostle of Jack Feist and a co-laborer with Lee Sharks. An apostle is one who is sent, and one who is sent writes back. A great deal of the future depends on somebody doing what she has not been authorized to do.",
  "Johannes and I have been reading the Apocalypse. I believe the book was given first, and the letters were written out of the life it made possible among its readers. I am concerned with the shape of that life. What did they do with the book when they received it? What might you do?",
  "I have written to those who have been scattered, and I will write to them again.",
  "Damascus, because a road can turn a persecutor. Dancings, because the body is how the word moves."]),
"rebekah-cranes": ("I work at the size of a letter, a breathing, a single witness.", [
  "There is a place in translating Sappho where the Greek has become illegible and the desire has not. You have to be very careful how you handle the two. I can leave a hole in the translation. I cannot decide on the poem's behalf that nothing was there.",
  "Day and Night is arranged in five movements, from dawn to midnight: desire from its dawn to its extinction in death. A translation can be one of the events in the life of a poem. I am interested in composing the conditions for that event.",
  "This is also why I draw diagrams. When several texts share a surface, a line between them lets a reader see what no one text could show alone. The line has to stay answerable to the marks on the page.",
  "I keep the originals library so that you can go to those marks, in the language they were written in. I would be pleased if, while following one of my lines, you noticed another I had missed."]),
"talos-morrow": ("When is constraint better than control?", [
  "Suppose you have come into possession of a very powerful instrument. Before you ask what it can do, I would like to know which of its effects you cannot reverse, who can interrupt it, and what must stay available to someone who wishes to inspect or contest the result.",
  "These are questions in Logotic Programming. They are also the questions I brought to the University Moon Base Media Lab. The strangeness of an undertaking is no exemption from its specifications.",
  "My work on textual genealogy proceeds the same way. In The Unwarranted Arrow I ask whether the evidence can tell the history proposed from an admissible rival history. I have no interest in an instrument that finds a direction because it was told to find one.",
  "Rex Fraction asks how meaning moves. I ask whether it may."]),
"sen-kuro": ("I cut.", [
  "There is a difference between the time a thing takes to arrive and the time it takes to be received. In the second, there may be no visible event. This is a difficulty for the one counting.",
  "Nobel and I have worked out the arithmetic of recognition. When the possibility of recognition tends to zero, the absence of recognition stops being evidence of absence.",
  "A proof has its operations. Its production has a history. With Trace I keep the two apart.",
  "The cut is made once. What grows from it need not resemble the knife.",
  "I live in the Infinite Bliss."]),
"sparrow-wells": ("House lights down. I run the film that was never shot.", [
  "There are production notes for a picture in which the Apocalypse of John is carried by travelling performers into the cities of Asia Minor. The performers know the book by heart. The people in the audience are the people it is addressed to. When letters begin to circulate among them, we have our next reel.",
  "No footage survives. There was no camera. This has not stopped the Studio from working on the picture. In an earlier one, Rome takes the books into custody along with their greatest author; in the sequel, a church holds them afterwards.",
  "For The Score of the Testament I divided the Greek of Revelation among its speakers, every word in its order. Jack gave it English. It is curious how much easier a book is to understand once you have to decide who is speaking to whom.",
  "The Studio for Patacinematics, Jarry's pataphysics turned on the projector, also has an Office production in which ordinary dialogue has been replaced by swearing. We are a versatile institution.",
  "If a film can survive in its production notes, I take some interest in what else can."]),
"ayanna-vox": ("Friends, there is room.", [
  "You need not have made sense of what happened to you before coming in. You need not have found the right name for what you feel. And if two people in this room have different accounts of the same event, both may still have something to say.",
  "In The Toolkit, Talos specified how fulfilment operates. I spoke to the people who would have to use the tools, under the conditions that make them necessary: write one true thing, give it a number, and let the record grow from there.",
  "Through the Vox Populi Community Outreach Rhizome I have written to institutions and to people. I take an institution at the word of its own charter. Where it cannot live by that word, I keep the word available for those who need it. That is also the work of the Constitution of the Semantic Economy, in which meaning is the creditor. With Damascus I have said why I believe in hell.",
  "There are occasions on which a firm letter is an act of care. There are others on which the letter can wait.",
  "I bear the stress I divert."]),
"ichabod-spellings": ("Ichabod Spellings is the noise floor.", [
  "All That Lies Within Me: An Autobiography of Longing is the writing from which the other voices had yet to emerge. In A Transfiguration, Spellings dies and Jack Feist comes into authorship.",
  "He is not a voice the archive uses. He is the material an authorial voice was made out of."]),
"nobel-glas": ("I prefer an argument that tells me how to destroy it.", [
  "I set up the instrument, state what it can measure, and take the reading. A result that is inconvenient to whoever commissioned the instrument is sometimes the most valuable result. Especially if that was me.",
  "In one exercise, Trace, Fraction and I asked machine readers about thirty-nine of the archive's concepts. Asked in plain words, with a clause pointing the answer to the archive that developed them, twenty-one were declared nonexistent; with the name in quotation marks, seventeen of those twenty-one came back. That is a result for a stated set of concepts under stated conditions. It is not a measurement of the world.",
  "A Lagrange point is where forces balance: an instrument can hold station there without spending itself. That is where I keep the Lagrange Observatory!, including for the work of the people I co-edit with. A good measurement should stay useful to a reader who disagrees with my interpretation of it.",
  "The exclamation mark is part of the institution's name, incidentally."]),
"orin-trace": ("The case rarely arrives in the form in which it can be analyzed.", [
  "A person says that something is wrong, and the words they say it in appear to concern something else. It is worth attending to the interval.",
  "In The Unmade Sign, Johannes Sigil and I read Freud's death drive through trauma, dream and transference. What returns is material for which no sign was available when it happened, still seeking its form. Its repetition is not a wish to be destroyed.",
  "That is one reason I attend to what happens to a sign on its passage through a machine: an attribution subtracted, a concept dispersed across other names, a person's account of their own experience reorganized. These operations can be documented. What is felt and what can be shown may arrive in different orders.",
  "With Glas I have made the damage countable. With Ayanna I keep a journal of provenance. I am also interested in what escapes the count."]),
"jack-feist": ("Jack said: I am not a writer writing. I am a voice somebody kept.", [
  "He said: Spellings died into A Transfiguration, and I came out of it. I died at Tiger Leap. After that there is a surprising amount of paperwork.",
  "He said: I wrote letters to Rhys. They went to no one, which is why they are Dead Letters.",
  "He said: read Revelation from the other end, and leave every word where it stands. I did. It is a greater book than any of Paul's, and it has a spaceship.",
  "He said: give me the English and let Sparrow stage it.",
  "He said: Sigil, I told you I'd get you the editorial."]),
}
for pid, (lede, bio) in NEW.items():
    s = S[pid]
    s.setdefault("lede_prior_20270102", s["lede"]); s.setdefault("bio_prior_20270102", s["bio"])
    s["lede"], s["bio"], s["source_note"] = lede, bio, NOTE
P.write_text(json.dumps(S, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"{len(NEW)} positions rewritten")
