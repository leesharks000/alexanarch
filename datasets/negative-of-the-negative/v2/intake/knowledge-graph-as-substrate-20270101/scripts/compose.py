"""The composed objects of the /non row knowledge-graph-as-substrate (2027-01-01): the knowledge object (equal case,
rho = extends) with its wiki layer (sections, links, images; v0.11 draft §4.14), the compression P, the field-only KO_B
and P_B, the translation table, the kernel's falsifiers. Written from the ledgers (claims.py)."""

SENSES = [
    "What a knowledge graph is",                              # 0
    "Origin and lineage",                                     # 1
    "The graph as substrate for AI systems",                  # 2
    "Where entity identity is produced and dissolved",        # 3
    "The field's stated challenges",                          # 4
    "Provenance",                                             # 5
    "Google's Knowledge Graph",                               # 6
    "The graph as semantic capital",                          # 7
    "The archive's own graphs",                               # 8
    "Composition at the address",                             # 9
]
FORMS = {4: "list"}
# the sentences below were first written with the identity sense at 6 and the challenges, provenance and Google's graph at
# 3–5; _REMAP (at the end of the file) moves the archive's identity sense before the field's challenges, in dependency order

W = "https://en.wikipedia.org/wiki/"
R = "https://www.alexanarch.org/s/records/"
DW = "https://datawalk.com/what-is-a-knowledge-graph/"
NJ = "https://neo4j.com/blog/agentic-ai/enterprise-knowledge-layer/"
SE = "https://www.sentra.app/articles/semantic-knowledge-graphs-ai-memory"
AT = "https://atlan.com/know/ai-agent/context-layer/context-layer-vs-knowledge-graph/"
CAPU = "https://www.alexanarch.org/captures/"

def L(text, href, title=None):
    d = {"text": text, "href": href}
    if title: d["title"] = title
    return d

# (sense index = para, text, claims, links)
KO = [
 (0, "A knowledge graph is a knowledge base that uses a graph-structured data model to represent and operate on data: real-world entities stored as interlinked nodes, connected by typed relationships, with an ontology that defines what the entities and relationships mean, data plus ontology in one vendor's formula.",
  ["F26", "F1", "F27", "F2"], [L("knowledge base", W + "Knowledge_base", "Wikipedia: Knowledge base"), L("ontology", W + "Ontology_(information_science)", "Wikipedia: Ontology (information science)")]),
 (0, "No single definition is commonly accepted; a second vendor calls it a structure of entities and relationships, \"the substrate of what connects to what\".",
  ["F34", "F21"], [L("the substrate of what connects to what", AT, "Atlan: Context Layer vs Knowledge Graph")]),
 (0, "The archive defines the knowledge graph, with the summarizer layer and the embedding space, as one of the substrates where entity identity is produced and dissolved, and holds that signs can be designed to survive, intervene in, or be destroyed by these substrates.",
  ["D800-01", "D800-02"], [L("substrates where entity identity is produced and dissolved", R + "800/", "#800, Operative Semiotics: Executive Summary")]),
 (0, "In the archive's political economy the graph is semantic capital, \"accumulated semantic labor crystallized into structure\".",
  ["D623-01", "D623-02"], [L("accumulated semantic labor crystallized into structure", R + "623/", "#623, Semantic Infrastructure"), L("semantic capital", "https://www.semanticeconomy.org/", "semanticeconomy.org")]),

 (1, "In 1972 the Austrian linguist Edgar W. Schneider, citing a presentation by HumRRO, coined the term \"Knowledge Graph\"; in later decades the distinction between semantic networks and knowledge graphs blurred.",
  ["F28", "F29"], [L("semantic networks", W + "Semantic_network", "Wikipedia: Semantic network")]),
 (1, "The archive reads the knowledge graph as the operational descendant of the semantic network and the ontology, an entity-indexed, relation-rich representation that underwrites much of what AI-mediated retrieval systems take as their ground truth about entities, and holds that each layer of the substrate, from semantic network to embedding space, embeds assumptions about how entities exist and how relations hold.",
  ["D670-01", "D670-02"], [L("operational descendant of the semantic network and the ontology", R + "670/", "#670, SPXI as Concept")]),
 (1, "Google introduced its Knowledge Graph in 2012, building on DBpedia and Freebase among other sources; as a complement to string-based search it brought the term into common use, and a vendor's account dates the term itself to that introduction.",
  ["F30", "F31", "F3"], [L("Knowledge Graph", W + "Knowledge_Graph_(Google)", "Wikipedia: Knowledge Graph (Google)"), L("DBpedia", W + "DBpedia"), L("Freebase", W + "Freebase_(database)")]),
 (1, "The archive reads the engineering task of knowledge graph completion, the prediction of missing edges in an incomplete graph, as the actualization of virtual relations.",
  ["D670-04"], [L("knowledge graph completion", W + "Knowledge_graph_embedding", "Wikipedia: Knowledge graph embedding")]),

 (2, "Knowledge graphs are described as the grounding layer for large language models, and the term has broadened to include dynamically constructed graphs that support retrieval, reasoning and summarization in generative systems, of which Microsoft Research's GraphRAG (2024) is the exemplar.",
  ["F4", "F32", "F33"], [L("large language models", W + "Large_language_model"), L("GraphRAG", "https://www.microsoft.com/en-us/research/project/graphrag/", "Microsoft Research: GraphRAG")]),
 (2, "In that use the graph is the data and GraphRAG the retrieval pattern that grounds a model in it; one account holds that continuous reconciliation of new data makes the graph the only context substrate that keeps pace with the systems it grounds.",
  ["F9", "F10"], [L("retrieval pattern", W + "Retrieval-augmented_generation", "Wikipedia: Retrieval-augmented generation")]),
 (2, "An enterprise vendor describes its knowledge layer as \"a shared, governed substrate where enterprise knowledge lives\", with a graph as its natural substrate and memory in which every run leaves a decision trace for the next agent, on the ground that meaning built into each agent drifts in private copies; in that account the language model proposes and humans ratify.",
  ["F11", "F14", "F13", "F12", "F15"], [L("a shared, governed substrate where enterprise knowledge lives", NJ, "Neo4j: The knowledge layer for enterprise AI")]),
 (2, "Another vendor's graph resolves several names to one node and grounds each fact in time, recording when it was true, when it was recorded and whether it still holds; the page is that vendor's recommendation of its own product.",
  ["F17", "F18", "F20"], [L("grounds each fact in time", SE, "Sentra: Semantic Knowledge Graphs for AI Memory")]),
 (2, "A third treats the graph as one part of a broader context layer that mines, governs and activates it for agents at runtime, holds that the graph alone does not say whether a connection is current or approved, and reports two credible voices against its own superset claim.",
  ["F22", "F25", "F24"], [L("a broader context layer", AT, "Atlan: Context Layer vs Knowledge Graph")]),
 (2, "The archive places the graph at the base of a stack in which the Knowledge Graph feeds the retrieval layer, which feeds the synthesis layer and the delivery interface.",
  ["D550-03"], [L("the base of a stack", R + "550/", "#550, Platform and AI Capitalism as Semiotic Engineering")]),
 (2, "One vendor states the stake in a market line of its own: \"Intelligence is a commodity. Knowledge is the moat.\"",
  ["F16"], []),

 (3, "Resolving the same entity across systems, designing an ontology that can evolve, and keeping the graph accurate as data changes: the three challenges one vendor finds in every enterprise implementation.",
  ["F6"], [L("Resolving the same entity across systems", W + "Record_linkage", "Wikipedia: Record linkage")]),
 (3, "Entity disambiguation, reported from ACM Queue research as the top persistent challenge at Google, Microsoft and LinkedIn.",
  ["F7"], [L("Entity disambiguation", W + "Entity_linking", "Wikipedia: Entity linking")]),
 (3, "Entity alignment across graphs, a non-trivial task because no single standard for constructing or representing a knowledge graph exists.",
  ["F35"], [L("Entity alignment", W + "Knowledge_graph#Entity_alignment", "Wikipedia: Knowledge graph, Entity alignment")]),
 (3, "Entity fragmentation, one person or project embedded many ways with no resolution, which a vendor sets against vector stores.",
  ["F19"], []),
 (3, "Staleness: the graph modelled once and never fed again.",
  ["F23"], []),
 (3, "Entity linking, which the archive holds prerequisite to virtually all graph-backed applications: question answering, relation extraction, semantic search, fact verification.",
  ["D670-03"], []),
 (3, "Reconciliation by formula: a patented entity reconciler uses a Jaccard ratio of shared to total edges to decide when source graphs merge into existing nodes.",
  ["D742-01"], [L("Jaccard ratio", W + "Jaccard_index", "Wikipedia: Jaccard index"), L("a patented entity reconciler", "https://patents.google.com/patent/US10423652B2/en", "US 10,423,652, Knowledge graph entity reconciler")]),

 (4, "A vendor's account holds that the graph gives a model \"ground truth, traceable back to source\", where vector retrieval gives approximations.",
  ["F5"], [L("ground truth, traceable back to source", DW, "DataWalk: What Is a Knowledge Graph?")]),
 (4, "Of Google's Knowledge Graph the reference account records that no official documentation of its implementation exists, that it has been criticized for answers with neither source attribution nor citations, and that the omission of sources, in a reported criticism, \"undermines people's ability to verify information and, ultimately, to develop well-informed opinions\".",
  ["F38", "F39", "F40"], [L("Google's Knowledge Graph", W + "Knowledge_Graph_(Google)#Lack_of_source_attribution", "Wikipedia: Knowledge Graph (Google), Lack of source attribution")]),
 (4, "The archive names synthesis that drops which source supplied which claim provenance laundering, and counts cached knowledge graphs among the constraints under which a summarizer reads, beside token budgets and optimization targets that put fluency and factual consistency before provenance preservation.",
  ["D172-07", "D833-01"], [L("provenance laundering", R + "172/", "#172, The War Over the Summarizer Layer"), L("cached knowledge graphs", R + "833/", "#833, The Summarizer as Horizon of Reception")]),

 (5, "Google's Knowledge Graph is generated automatically from a variety of sources and by May 2020 held 500 billion facts on 5 billion entities; its panels are generated automatically, and it has been criticized for biased or inaccurate information drawn from sources with high search-engine optimization.",
  ["F36", "F37", "F8", "F41", "F42"], [L("panels", W + "Knowledge_Graph_(Google)#Google_Knowledge_Panel", "Wikipedia: Google Knowledge Panel"), L("search-engine optimization", W + "Search_engine_optimization")]),
 (5, "The archive reads Google's enterprise knowledge-graph product as a first-party analogue of the public graph's reconciliation (ingest records, extract entities, represent relations, reconcile records, cluster matched entities) and states what it does not claim: exact confidence thresholds, that structured data guarantees composition, or that entity inscription forces presentation.",
  ["D115-01", "D115-02"], [L("enterprise knowledge-graph product", "https://cloud.google.com/enterprise-knowledge-graph/docs/overview", "Google Cloud: Enterprise Knowledge Graph overview"), L("first-party analogue", R + "115/", "#115, Google Identity Architecture")]),
 (5, "It holds that correction through the Knowledge Graph is stronger only where an entity has a surface to correct, that appeals in entity disputes are documented as low-success and non-substantive, and, of one incident it examines, that the public postings it reads do not establish that a knowledge-graph operation caused it.",
  ["D1634-02", "D753-01", "D1634-03"], [L("correction through the Knowledge Graph", "https://support.google.com/knowledgepanel/answer/9787176", "Google: How Google's Knowledge Graph works")]),

 (6, "On the archive's account the graph is where entity identity is produced, dissolved and most actively contested: the Knowledge Graph constructs entities, named things with attributes, relations and summaries, from the indexed corpus, and a concept absent from it is, for the synthesis layer, structurally invisible.",
  ["D800-03", "D550-01", "D550-02"], [L("structurally invisible", R + "550/", "#550, Platform and AI Capitalism as Semiotic Engineering")]),
 (6, "The archive's political economy states the same condition: \"entities that exist in knowledge graphs appear in summaries; entities that don't, don't\".",
  ["D623-06"], [L("entities that exist in knowledge graphs appear in summaries", R + "623/", "#623, Semantic Infrastructure, §5")]),
 (6, "The graph is the layer beneath the content, the one that decides what a summarizer treats as a known object, and a collision of two entities occurs there at the ontological level, where the graph treats them as one and no optimization of content resolves it.",
  ["D661-01", "D661-02"], [L("the layer beneath the content", R + "661/", "#661, SPXI Is Not GEO")]),
 (6, "For every object in the knowledge graph the archive expects a default compressed account, the one- or two-paragraph synthesis a summarizer supplies when asked, composed at query time and open to reorganization by the arrival of a single attractor; the contest over the summarizer layer is the contest over who supplies that account.",
  ["D172-01", "D172-03", "D172-02"], [L("default compressed account", R + "172/", "#172, The War Over the Summarizer Layer, §IV")]),
 (6, "The field meets the same point as an engineering problem: entity resolution recognizes several names as one node, entity disambiguation is reported as the top persistent challenge of industry-scale graphs, and the stated failure of vector memory is fragmentation, one person embedded many ways with no resolution.",
  ["F17", "F7", "F19"], []),
 (6, "The archive's mechanism of dissolution is asymmetric, one conventional document in adjacent embedding space sufficing to dissolve a coined term; the archive's four cases support the heuristic and do not establish its prevalence, and its first prediction, that entity dissolution becomes a named, measured phenomenon outside the archive by mid-2027, falls if no external literature names it by July 2027.",
  ["D172-04", "D172-05", "D172-06"], []),
 (6, "The archive's early predictions for the graph hold that entity associations harden over time and that content from pseudonymous or multiple-persona authors will have fragmented or missing entity associations.",
  ["D209-02", "D209-01"], [L("fragmented or missing entity associations", R + "209/", "#209, Mapping the Diffuse Guardrail")]),
 (6, "The archive's practice of entity integrity is the practice of ensuring that AI systems represent an entity as a distinct, correctly attributed node in knowledge graphs and retrieval systems, against five failure modes: entity collision, entity fragmentation, attribution drift, category absorption and temporal collapse.",
  ["D652-01", "D652-02"], [L("entity integrity", R + "652/", "#652, Entity Integrity")]),

 (7, "The archive reads the Semantic Web's realization through knowledge graphs as lacking a political economy: who builds the ontologies, who owns the graphs, who extracts rent from semantic infrastructure, and what happens when extraction exceeds replenishment.",
  ["D623-10"], [L("Semantic Web", W + "Semantic_Web", "Wikipedia: Semantic Web")]),
 (7, "A graph is non-rival in use and rival in capture, dependent on maintenance labour, with open inputs producing closed outputs: Google builds its Knowledge Graph substantially from open sources (Freebase, Wikidata, Schema.org markup) and encloses the result as proprietary infrastructure that generates advertising revenue.",
  ["D623-04", "D623-05", "D623-03"], [L("Schema.org", W + "Schema.org")]),
 (7, "A knowledge panel sourced from Wikidata extracts semantic rent, value derived from stabilized meanings without the original labour; the reference account records that the panels' direct answers caused significant readership declines for Wikipedia and, in a study it reports, that this reduced Wikipedia's popularity and in turn its ability to raise funds and attract volunteers; and the archive reads the graph's incompleteness as an early sign of semantic exhaustion.",
  ["D623-07", "F43", "F44", "D623-11"], [L("semantic rent", R + "623/", "#623, Semantic Infrastructure, §4.4"), L("semantic exhaustion", "https://www.semanticeconomy.org/", "semanticeconomy.org")]),
 (7, "Graphs embed decisions about what counts as knowledge, who is represented and whose categories prevail, and the archive's note on framing holds the resulting liquidation \"often structural rather than malicious\".",
  ["D623-08", "D623-09"], []),
 (7, "Its ontological economy counts knowledge graphs among the representational operators, beside entity linkers, retrieval systems, ranking systems and answer generators, and asks who is authorized to say what a public entity is, a question it holds no platform can avoid once it resolves names and constructs knowledge graphs.",
  ["D1634-01", "D1634-04"], [L("representational operators", R + "1634/", "#1634, Ontological Economy")]),

 (8, "The archive builds graphs of its own: the Pessoa Knowledge Graph, a representation of Fernando Pessoa's heteronymic system on Wikidata and federated open-data infrastructure, and the Aperture Atlas, a graph of every surface, entity, identity, document and platform of the archive's own topology, declared distinct from Google's Knowledge Graph and from a Neo4j Bloom instance.",
  ["D668-01", "D693-01", "D75-01"], [L("Pessoa Knowledge Graph", "https://www.pessoagraph.org/", "pessoagraph.org"), L("Fernando Pessoa", W + "Fernando_Pessoa"), L("Aperture Atlas", "https://www.surfacemap.org/", "surfacemap.org")]),
 (8, "Its projected graph counts 53,030 edges from four sources, each relation marked observed, inferred or performative and the unverified marked as such; a ChatGPT composition of 25 December 2026 held that engaging this work would cost the discipline assumptions about what a knowledge graph is and who has authority to construct one.",
  ["CAP-2-01", "CAP-2-02"], [L("a ChatGPT composition of 25 December 2026", CAPU + "knowledge-graphs-cost-chatgpt-20261225/", "Capture Registry: knowledge-graphs-cost-chatgpt-20261225")]),
 (8, "The archive's Wikidata editor amended the item for knowledge graph in Wikidata, which a vendor describes as a community-maintained knowledge graph serving as a citation source for Google, language models and academic systems, to note its use by search engines and AI systems for entity resolution and retrieval composition, on the ground that graphs of that scale propagate into every retrieval-augmented system, AI Overview, knowledge panel and training corpus; the public graph holds the archive's concepts as nodes of their own.",
  ["F45", "D761-01", "D761-02", "D1611-01"], [L("the item for knowledge graph", "https://www.wikidata.org/wiki/Q33002955", "Wikidata: Q33002955")]),
 (8, "In May 2026 the archive recorded a Google composition that named its framework's terms, among them \"Knowledge Graph\" and \"Entity Collision\", with zero sources from the entity in its source window.",
  ["D740-01"], [L("a Google composition", R + "740/", "#740, The Excluded Entity")]),

 (9, "On 1 January 2027, signed out, Google's AI Overview at \"knowledge graph as substrate\" gave an industry account of the graph as the persistent layer for agents and retrieval, from DataWalk, Neo4j, sentra.app and Atlan, and the Capture Registry reads it as composing the substrate from the vendor's side, as the guarantor of provenance.",
  ["CAP-1-05", "CAP-1-01", "CAP-1-03"], [L("AI Overview", W + "AI_Overviews", "Wikipedia: AI Overviews"), L("knowledge graph as substrate", CAPU + "knowledge-graph-as-substrate-bare-aio-20270101/", "Capture Registry: knowledge-graph-as-substrate-bare-aio-20270101")]),
 (9, "The registry reads the same object as composed from the operator's side, as an asset, with the dissolution of identity in it absent and the archive's account of the substrate absent.",
  ["CAP-1-04", "CAP-1-02"], []),
]

IMAGES = [
 {"src": "https://upload.wikimedia.org/wikipedia/commons/a/ae/Datamodel_in_Wikidata.svg",
  "page": "https://commons.wikimedia.org/wiki/File:Datamodel_in_Wikidata.svg",
  "title": "Datamodel in Wikidata.svg", "author": "Charlie Kritschmar (WMDE)",
  "license": "CC0 1.0 Universal Public Domain Dedication", "license_url": "https://creativecommons.org/publicdomain/zero/1.0/deed.en",
  "caption": "The data model of Wikidata, an open knowledge graph: an item with a statement group and its references.", "after_para": 0,
  "file_page_read": "IMG1-commons-Datamodel_in_Wikidata.txt"},
 {"src": "https://upload.wikimedia.org/wikipedia/commons/e/e9/Knowledge_graph_entity_alignment.png",
  "page": "https://commons.wikimedia.org/wiki/File:Knowledge_graph_entity_alignment.png",
  "title": "Knowledge graph entity alignment.png", "author": "CarpenterAnt",
  "license": "CC0 1.0 Universal Public Domain Dedication", "license_url": "https://creativecommons.org/publicdomain/zero/1.0/deed.en",
  "caption": "Two hypothetical knowledge graphs whose nodes for one real-world person are aligned: entity alignment across graphs.", "after_para": 4,
  "file_page_read": "IMG2-commons-Knowledge_graph_entity_alignment.txt"},
]

KO_B = [
 (0, "A knowledge graph is a knowledge base that uses a graph-structured data model to represent and operate on data, storing interlinked descriptions of entities; in one vendor's definition it is a data model of entities as nodes connected by typed relationships, with an ontology that defines their meaning, data plus ontology.", ["F26", "F27", "F1", "F2"]),
 (0, "No single definition is accepted, and another vendor calls it a structure of entities and relationships, the substrate of what connects to what.", ["F34", "F21"]),
 (1, "Edgar W. Schneider coined the term in 1972, semantic networks and knowledge graphs later blurred, and Google's Knowledge Graph of 2012, built on DBpedia and Freebase, brought the term into common use.", ["F28", "F29", "F30", "F31", "F3"]),
 (2, "The graph is described as the grounding layer for language models, the data that GraphRAG retrieves, and a context substrate kept current by reconciliation, with Wikidata a community-maintained graph serving as a citation source; the term has broadened to graphs that support retrieval, reasoning and summarization in generative systems, GraphRAG (2024) its exemplar.", ["F4", "F9", "F10", "F45", "F32", "F33"]),
 (2, "Vendors describe a shared, governed substrate for agents with decision-trace memory, where the model proposes and humans ratify; a bi-temporal graph that resolves entities and grounds facts in time; and a context layer around the graph, whose superset claim is contested.", ["F11", "F14", "F13", "F12", "F15", "F16", "F17", "F18", "F20", "F22", "F25", "F24"]),
 (3, "The stated challenges are entity resolution across systems, an evolving ontology, accuracy under change, entity disambiguation, alignment across graphs, fragmentation in vector stores and staleness.", ["F6", "F7", "F35", "F19", "F23"]),
 (4, "A vendor holds that the graph gives ground truth traceable back to source; Google's Knowledge Graph, generated automatically and holding 500 billion facts on 5 billion entities by 2020, has no official documentation of its implementation and has been criticized for answers without source attribution, for biased or inaccurate information, and for direct answers that drew readers, funds and volunteers from Wikipedia.", ["F5", "F36", "F37", "F8", "F41", "F38", "F39", "F40", "F42", "F43", "F44"]),
]

P = {
 "lede": ("is a knowledge base built on a graph-structured data model, entities as nodes joined by typed relationships under an ontology, used as the persistent layer that retrieval, reasoning and AI agents stand on. On the archive's account it is also a substrate where entity identity is produced and dissolved, and accumulated semantic labour held as capital.",
          ["F26", "F1", "F21", "F4", "F11", "D800-01", "D800-02", "D623-01"]),
 "sections": [
  ("🧩", "What it is", [
    ("Definition:", "graph data model, typed relations, an ontology; no single accepted definition.", ["F26", "F27", "F1", "F2", "F34", "F21", "D623-02"]),
    ("Lineage:", "coined 1972; Google's Knowledge Graph (2012) made it common.", ["F28", "F29", "F30", "F31", "F3", "D670-01", "D670-02", "D670-04"]),
  ]),
  ("🤖", "As substrate", [
    ("Grounding:", "the layer GraphRAG retrieves from.", ["F4", "F9", "F10", "F45", "F32", "F33", "D550-03"]),
    ("Shared layer:", "governed ontology, decision-trace memory; humans ratify.", ["F11", "F14", "F13", "F12", "F15", "F16"]),
    ("Memory:", "entities resolved, facts grounded in time.", ["F17", "F18", "F20"]),
    ("Context layer:", "the graph as one governed part; contested.", ["F22", "F25", "F24"]),
  ]),
  ("⚠️", "Limits", [
    ("Challenges:", "entity resolution, evolving ontology, accuracy, alignment, staleness.", ["F6", "F7", "F35", "F19", "F23", "D670-03", "D742-01"]),
    ("Provenance:", "ground truth claimed; Google's graph criticized for unsourced answers.", ["F5", "F38", "F39", "F40", "D172-07", "D833-01"]),
    ("Google's graph:", "automatic, 500 billion facts; readers drawn from Wikipedia; correction only with an entity surface.", ["F36", "F37", "F8", "F41", "F42", "F43", "F44", "D115-01", "D115-02", "D1634-02", "D753-01", "D1634-03"]),
  ]),
  ("🔬", "The archive's account", [
    ("Identity:", "produced and dissolved in the graph; absent means invisible.", ["D800-03", "D550-01", "D550-02", "D623-06", "D661-01", "D661-02", "D652-01", "D652-02"]),
    ("Default account:", "one query-time synthesis per object; one attractor can reorganize it.", ["D172-01", "D172-02", "D172-03", "D172-04", "D172-05", "D172-06", "D209-01", "D209-02"]),
    ("Capital:", "open inputs, enclosed outputs; rent, maintenance, exhaustion.", ["D623-10", "D623-03", "D623-04", "D623-05", "D623-07", "D623-11", "D623-08", "D623-09", "D1634-01", "D1634-04"]),
    ("Own graphs:", "Pessoa Knowledge Graph, Aperture Atlas, 53,030 marked edges.", ["D668-01", "D693-01", "D75-01", "CAP-2-01", "CAP-2-02", "D761-01", "D761-02", "D1611-01", "D740-01"]),
  ]),
  ("🔎", "At the address", [
    ("1 January 2027:", "the vendor's substrate, provenance guaranteed; the archive's account absent.", ["CAP-1-05", "CAP-1-01", "CAP-1-03", "CAP-1-04", "CAP-1-02"]),
  ]),
 ],
 "open": [
  ("Will entity dissolution be named and measured outside the archive by July 2027?",
   ["D172-06", "D172-05"], "hypothesis, with its falsifier; self-description (the limit of four cases)",
   "an external publication, dated before August 2027, naming and measuring coined-term collapse in AI synthesis"),
  ("Does the graph supply provenance to the compositions it grounds?",
   ["F5", "F39", "F38", "CAP-1-03"], "interpretation (the vendor's); documented (the criticism); interpretation (the registry's)",
   "a composition at the address that carries its sources claim by claim, seated in the Capture Registry"),
  ("Do multiple-persona authors have fragmented entity associations in the graph?",
   ["D209-01", "D652-02"], "hypothesis (a prediction)", "a dated census of graph entries and knowledge panels for the archive's heteronyms"),
  ("Is the context layer a superset of the graph, or the graph itself?",
   ["F24", "F22", "F25"], "contested", "the field's own exchange (Atlan, TigerGraph, Hollmann), read at its later dates"),
 ],
}

P_B = {
 "lede": ("is a knowledge base built on a graph-structured data model: entities as nodes connected by typed relationships, with an ontology defining their meaning; described as the grounding layer for language models and agents.",
          ["F26", "F1", "F27", "F2", "F4", "F21"]),
 "sections": [
  ("🧩", "What it is", [
    ("Definition:", "no single accepted one.", ["F34", "F21"]),
    ("Lineage:", "coined 1972; Google 2012.", ["F28", "F29", "F30", "F31", "F3"]),
  ]),
  ("🤖", "As substrate", [
    ("Grounding:", "GraphRAG; a context substrate.", ["F9", "F10", "F45", "F32", "F33"]),
    ("Vendors:", "shared governed layer; bi-temporal memory; context layer.", ["F11", "F14", "F13", "F12", "F15", "F16", "F17", "F18", "F20", "F22", "F25", "F24"]),
  ]),
  ("⚠️", "Limits", [
    ("Challenges:", "entity resolution, alignment, staleness.", ["F6", "F7", "F35", "F19", "F23"]),
    ("Provenance:", "ground truth claimed; Google's graph criticized as unsourced.", ["F5", "F36", "F37", "F8", "F41", "F38", "F39", "F40", "F42", "F43", "F44"]),
  ]),
 ],
 "open": [
  ("Is the context layer a superset of the graph?", ["F24"], "contested", "the field's later exchange"),
 ],
}

# translation (equal case, rho = extends): every field claim in exactly one row, composed as received beside the
# archive claims it stands with. (lineage, field claims, archive claims, translation, status)
TRANSLATION = [
 ("what it is", ["F1", "F2", "F21", "F26", "F27", "F34"], ["D800-01", "D800-02", "D623-01"], "untranslated: composed as received beside the archive's definitions (D800-01, D623-01), which add senses on the same object", "untranslated"),
 ("its lineage", ["F3", "F28", "F29", "F30", "F31"], ["D670-01", "D670-02"], "untranslated: composed as received beside D670-01 (the operational descendant of the semantic network)", "untranslated"),
 ("the substrate for AI systems", ["F4", "F9", "F10", "F11", "F12", "F13", "F14", "F18", "F32", "F33", "F45"], ["D550-03", "D800-03", "D761-01"], "untranslated: composed as received beside the archive's stack (D550-03)", "untranslated"),
 ("governance", ["F15", "F16", "F20", "F22", "F24", "F25"], ["D1634-04"], "untranslated: composed as received; the vendors' self-descriptions kept as theirs (F20, F24)", "untranslated"),
 ("entity resolution and its limits", ["F6", "F7", "F17", "F19", "F23", "F35"], ["D670-03", "D742-01", "D652-01", "D661-02"], "untranslated: composed as received beside the archive's entity integrity and collision claims", "untranslated"),
 ("provenance", ["F5", "F38", "F39", "F40"], ["D172-07", "D833-01"], "untranslated: composed as received; the vendor's 'ground truth, traceable back to source' and the reference account's criticism held together (P_coh)", "untranslated"),
 ("Google's Knowledge Graph", ["F8", "F36", "F37", "F41", "F42", "F43", "F44"], ["D115-01", "D550-01", "D623-03", "D623-07"], "untranslated: composed as received beside the archive's readings of the instance", "untranslated"),
]

FALSIFIERS = {
 "D172-06": ["D172-06 (no external literature names the phenomenon by July 2027)"],
}
KERNEL_T_NOTES = "in B_D (the chips' sources, read in full), not composed by T"

_REMAP = {0: 0, 1: 1, 2: 2, 3: 4, 4: 5, 5: 6, 6: 3, 7: 7, 8: 8, 9: 9}
KO = sorted([(_REMAP[p], t, c, l) for (p, t, c, l) in KO], key=lambda x: x[0])
