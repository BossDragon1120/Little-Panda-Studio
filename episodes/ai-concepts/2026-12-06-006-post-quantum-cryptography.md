---
series: ai-concepts
format: carousel
background: photo
photo: "assets/photos/fort-mason-pier.jpg"
look: lattice-vault
number: 6
title: "Post-quantum cryptography: new locks, new math"
theme: tech                   # business | leadership | tech | ai | m&a
date: 2026-12-06
source: "NIST PQC standards (2024), NIST IR 8547, Apple iMessage PQ3"
hook_pattern: stakes
fun_device: none              # humor | quiz | mystery | game | myth-vs-fact | none
engagement_ask: none          # comment-question | tag-a-friend | save | poll | none
slides: 2
status: posted               # draft | final | posted
posted: ""
tiktok: ""
---

# Post-quantum cryptography (PQC): 2-slide photo post (posted, 2026-12-06, on Dana's Fort Mason photo)

**Final files:**
- [`2026-12-06-006-post-quantum-cryptography/slide1-hook.png`](2026-12-06-006-post-quantum-cryptography/slide1-hook.png)
- [`2026-12-06-006-post-quantum-cryptography/slide2-info.png`](2026-12-06-006-post-quantum-cryptography/slide2-info.png)

Post as a TikTok photo carousel, in this order:
1. `pqc-slide1-hook.png`: "The locks on your texts and bank may have an expiry date. A new kind of computer could pick them. The fix has a name." + Swipe for why.
2. `pqc-slide2-info.png`: "New locks, new math." Analogy (the browser padlock is a math puzzle; a big quantum computer could be a master key; PQC = new puzzles, runs on today's phones), "Why now: steal now, open later" (Apple iMessage 2024), US timeline 2024 / 2030 / 2035. v2 (Dana, 2026-12-06): text made bigger for phones and the "How close? Not yet" qubit comparison box removed (not clear enough).

**Title, description + hashtags (copy-paste):**
```
The locks on your phone may have an expiry date 🔐

Your bank, texts and passwords are protected by math puzzles that normal computers can't crack. A big enough quantum computer could. Post-quantum cryptography swaps in new puzzles it can't crack, and the switch has already started: Apple added it to iMessage in 2024.

#PostQuantum #Cybersecurity #QuantumComputing #TechExplained #TechTok #LearnOnTikTok
```

**Hook line on its own:**
```
The locks on your texts and bank may have an expiry date. A new kind of computer could pick them. The fix has a name.
```

**Look:** "lattice vault": midnight background with a faint dot lattice (a nod to lattice math, which most new locks use), padlocks, violet = quantum threat, cyan = new locks, brass gold labels. Anton + Inter. Main slides (Dana's newer photo, 2026-12-06): foggy Fort Mason pier with the Golden Gate Bridge (`bg-fort-mason.jpg`, `PALETTE=fortmason`, light version): photo natural, zoomed so the bridge sits above the panel and the white truck at the bottom right is out of frame (`TOP_CUT=0.2 CROP_X=0 CROP_Y=0`), fog-cream glass, deep slate-green text, red-roof red for the quantum threat, water jade for the new locks, ochre labels. Saved alternate: `*-victorian.png`, red brick + navy Victorian with white trim (`bg-victorian.jpg`, `PALETTE=victorian`): photo kept natural, navy glass from the siding, trim-white text, brick red for the quantum threat, sky blue for the new locks, brass labels. The no-photo midnight versions are `*-lattice.png`.

**Layman check:** analogy = the padlock in the browser bar + "master key" (relatable, explicit). Example = Apple adding new locks to iMessage in 2024 (named, true).

## Fact check
- **Standards:** NIST finalized the first three PQC standards in August 2024: FIPS 203 (ML-KEM), 204 (ML-DSA), 205 (SLH-DSA). https://csrc.nist.gov/Projects/Post-Quantum-Cryptography
- **Timeline:** NIST IR 8547 (final Oct 27, 2026): quantum-vulnerable algorithms like RSA and ECC deprecated after 2030, disallowed after 2035 under NIST standards. Slide: "2030 old locks phased out, 2035 retired", labelled as the US (NIST) plan. https://www.encryptionconsulting.com/nist-ir-8547-final-pqc-transition/
- **Steal now, open later:** Apple, "iMessage with PQ3" (Feb 21, 2024; shipped iOS 17.4): attackers "collect large amounts of today's encrypted data and file it all away for future reference" until a quantum computer can decrypt it. https://security.apple.com/blog/imessage-pq3/
- **How close (removed from the slide in v2, kept for reference):** Google Security blog on Gidney 2025 (arXiv 2505.15917): RSA-2048 could be broken by about 1 million noisy qubits in about a week (2019 estimate: 20 million). Today's machines with relevant error rates have roughly 100 to 1,000 qubits. https://blog.google/security/tracking-cost-of-quantum-factori/
- **Hedges kept on purpose:** "may have an expiry date" (no one knows when, or for sure if, such a machine arrives); "isn't known to crack" (new puzzles have no known quantum attack, not a proof); "common lock" = RSA-2048.
- "Runs on the phones we already have": PQC is ordinary software on ordinary computers, unlike quantum key distribution, which needs special hardware.

Source spec: `src/pqc.py` (explainer-carousel skill). Render with the Fort Mason photo: `TOP_CUT=0.2 CROP_X=0 CROP_Y=0 PALETTE=fortmason MIN_SLIDES=2 python3 ../explainer_carousel.py pqc.py --photo bg-fort-mason.jpg --out out/pqc-fm`. Victorian alternate: `PALETTE=victorian MIN_SLIDES=2 python3 ../explainer_carousel.py pqc.py --photo bg-victorian.jpg --out out/pqc-victorian` (PLATE_A default 190, CROP_X/CROP_Y move the crop). No-photo: drop PALETTE and --photo.
