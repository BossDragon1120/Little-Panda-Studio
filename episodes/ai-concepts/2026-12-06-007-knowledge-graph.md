---
series: ai-concepts
format: carousel
background: photo
photo: "assets/photos/cat-and-smoothie.jpg"
look: conspiracy-board
number: 7
title: "Knowledge graphs, explained by a cat"
theme: ai                   # business | leadership | tech | ai | m&a
date: 2026-12-06
source: "Google Knowledge Graph (2012); W3C RDF 1.1 Concepts"
hook_pattern: mystery
fun_device: mystery              # humor | quiz | mystery | game | myth-vs-fact | none
engagement_ask: tag-a-friend          # comment-question | tag-a-friend | save | poll | none
slides: 2
status: posted              # draft | final | posted
posted: "2026-12-07"
tiktok: ""
---

# Knowledge graph terms: 2-slide photo post (FINAL, posted 2026-12-07; v3, on Dana's cat + mango smoothie photo; v3 makes "knowledge graphs" the biggest words on both slides, per Dana)

**Model example** for the AI Concepts 2-slide format (Dana, 2026-12-07): the topic name is the biggest text on both slides, the joke carries it, the caption ends with a tag-a-friend ask.

**Final files:**
- [`2026-12-06-007-knowledge-graph/slide1-hook.png`](2026-12-06-007-knowledge-graph/slide1-hook.png)
- [`2026-12-06-007-knowledge-graph/slide2-info.png`](2026-12-06-007-knowledge-graph/slide2-info.png)

Post as a TikTok photo carousel, in this order:
1. `knowledge-graph-slide1-hook.png`: huge red "KNOWLEDGE GRAPHS", then "are AI's conspiracy board. Pins. Red string. One very guilty cat." + suspect polaroid + Swipe to crack the case.
2. `knowledge-graph-slide2-info.png`: big red "KNOWLEDGE GRAPHS" header, then "The case: who's after the smoothie?" Mr. Whiskers (polaroid of Dana's cat), the mango smoothie (polaroid), the cafe table and you (on your phone) are pinned cards (nodes), red strings are the relationships (edges: "sits on", "ignores"), a sticky note holds properties (fur white, alibi none). Glossary: node (entity), edge (relationship), property, triple. Verdict: it will be the cat. AI follows the edges to answer questions; Google Search has used a knowledge graph since 2012.

**Title, description + hashtags (copy-paste):**
```
Knowledge graphs, explained by a cat 🐈🥭🔍

A knowledge graph is how AI connects the dots, like a detective's conspiracy board. Every thing is a pin (a node), every red string is a relationship (an edge), and sticky notes hold the details (properties). Follow the strings and the answer falls out. Tag the friend whose cat would 100% steal this smoothie.

#KnowledgeGraph #AIConcepts #AIExplained #TechTok #LearnOnTikTok #CatsOfTikTok
```

**Hook line on its own:**
```
Knowledge graphs are AI's conspiracy board. Pins. Red string. One very guilty cat.
```

**Look:** "conspiracy-board": Dana's photo (white cat beside a mango smoothie at a mountain cafe, `bg-cat-smoothie.jpg`) full bleed behind the case file, with polaroid crops of the cat and the smoothie as pinned evidence. No-photo version on drawn cork: `*-cork.png`. Case file details: pinned case-file paper, index cards with pushpins, red string for edges, yellow sticky note for properties. Anton heads, Permanent Marker string labels, Special Elite typewriter labels, Inter body.

**Why it should get more likes and saves:** a running joke people relate to (cats eyeing food that is not theirs), Dana's own cat photo, a whodunit that pays off on the swipe, and a caption that asks people to tag a friend (tags and shares push reach).

**Layman check:** analogy = a detective's corkboard with pins and red string (everyone has seen one in a crime show). Example = Dana's own cat photo, a smoothie and a cafe table (relatable, explicit). Real-world tie = Google Search's info box (true, since 2012).

## Fact check
- **Google Knowledge Graph:** announced May 16, 2012 ("Introducing the Knowledge Graph: things, not strings"); it powers the info panel beside search results. https://blog.google/products/search/introducing-knowledge-graph-things-not/
- **Terms:** node (entity), edge (relationship), property (attribute on a node or edge) and triple (subject, predicate, object) are the standard terms (property graphs; W3C RDF 1.1 Concepts for triples). https://www.w3.org/TR/rdf11-concepts/
- "AI follows the edges to answer questions": search engines and graph-based RAG systems answer by walking from one node to the next along edges. Worded as how it works, not as a claim that all AI uses graphs.
- The verdict is a joke: the graph only shows the cat and the smoothie are on the same table.

Source spec: `src/knowledge_graph.py` (explainer-carousel skill). Render: `MIN_SLIDES=2 python3 ../explainer_carousel.py knowledge_graph.py --out out/kg`. With Dana's photo (main version): `BG=bg-cat-smoothie.jpg MIN_SLIDES=2 python3 ../explainer_carousel.py knowledge_graph.py --out out/kg-cat` (CROP_X / CROP_Y move the crop).
