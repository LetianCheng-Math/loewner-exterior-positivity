# Sources, prior work and search limits

Search date 25 December 2026. No prior proof or disproof of the precise exterior assertion was identified in the material checked. This is a search result, not a certification of originality or a claim that the question has been continuously studied since 1953.

## What Loewner actually proposed

Charles Loewner, [On generation of solutions of the biharmonic equation in the plane by conformal mappings](https://doi.org/10.2140/pjm.1953.3.417), Pacific Journal of Mathematics 3 (1953), 417–436.

| Printed page | What to compare |
| --- | --- |
| [419](https://msp.org/pjm/1953/3-2/pjm-v3-n2-p11-p.pdf#page=4) | Definition of a pole at infinity and the normalization of the logarithmic term |
| [426](https://msp.org/pjm/1953/3-2/pjm-v3-n2-p11-p.pdf#page=11) | Lemma 3 and the positive coefficient of quadratic growth |
| [433](https://msp.org/pjm/1953/3-2/pjm-v3-n2-p11-p.pdf#page=18) | The conjecture immediately before Theorem 3, then the equivalence of the signs of the Green function and its Laplacian under convexity |
| [435–436](https://msp.org/pjm/1953/3-2/pjm-v3-n2-p11-p.pdf#page=20) | Equation (50), the harmonic auxiliary function, and Loewner’s use of it under a sign hypothesis |

The manuscript credits the auxiliary function to Loewner. The proposed argument evaluates its normal derivative at a hypothetical first contact, excludes a constant auxiliary function and continues from a ball. Referring to this as *Loewner’s exterior clamped plate conjecture* describes the subject of the original passage. There are other, unrelated conjectures associated with Loewner.

Gábor Szegő’s [paper immediately following Loewner’s](https://msp.org/pjm/1953/3-2/pjm-v3-n2-p12-p.pdf) constructs sign-changing examples using a circular slit. A curved slit does not enclose a convex body. The classical sign changes **inside** bounded ellipses are discussed in [Gazzola, Grunau and Sweers, Remark 6.4](https://www.mi.uni-koeln.de/~gsweers/pdf/GGS.pdf#page=200). The same book supplies the [Dirichlet estimate in Corollary 2.21](https://www.mi.uni-koeln.de/~gsweers/pdf/GGS.pdf#page=60) used on the smooth inverted domains.

## The capacity comparison

* [Vladimir Maz’ya, Section 5.13, Problem 34](https://link.springer.com/article/10.1007/s00020-018-2460-8) concerns compact sets in general and several differential orders. The draft treats convex sets and order four.
* [Honggang Li, Theorem 1.1](https://arxiv.org/pdf/2611.39554#page=3) gives overshoot above two for unions of disjoint balls for the biharmonic problem in dimensions at least nine. Convexity excludes this geometry. This preprint motivates the comparison and is not an input to the proof.
* A [separate public draft on overshoot](https://github.com/aadrianvv/kiwi-math-slopdrop/blob/738c7e7c39a040b8f484f5bc2f2b74e720e130b5/results/analysis-probability-and-optimization/s0413-mazya-polyharmonic-capacity/PROOF.md) also uses unions of many disjoint balls. The selected [elasticity manuscript](https://github.com/SauersML/group-approximation/blob/8e2f9299d4cb989ef73d9c5829b2a20864b80dc0/research/elastic-fields-are-unbounded-for-large-alpha-proof.md) cites Li in another setting.

## Bibliographic search

The review included title and citation searches using [OpenAlex](https://openalex.org/W2046557222), [OpenCitations](https://api.opencitations.net/index/v2/citations/doi:10.2140/pjm.1953.3.417), [Semantic Scholar](https://www.semanticscholar.org/paper/8519746ba29635dc67bb1c4250be72499e7ebc5a), zbMATH Open, arXiv and general web search. The OpenAlex citing list returned 29 records, OpenCitations 22 and Semantic Scholar 38. These lists overlap, include duplicates and differ in coverage. Titles were screened and selected sources read. This was not a full-text review of every cited work.

Searches varied the spelling Loewner/Löwner and combined terms such as *pole at infinity*, *exterior of a convex curve*, *biharmonic Green function*, *clamped plate*, *bilaplacian*, *Hadamard*, *convex hole*, *hoop stress*, *biaxial tension*, *capacitary potential*, *polyharmonic capacity* and *Maz’ya Problem 34*. The elasticity terms were used to look for alternative formulations. No equivalence with a particular engineering load is assumed in the proof.

## GitHub checks

The main scan covered **33 public repositories, 7,173 branch names and 7,140 non-default branches**. For example, blakestone-x/math had 4,779 branches, grandchallenge/MATH-PROGRAMME 2,126 and google-deepmind/formal-conjectures 61. The set includes alexlegeartis/MathNotSlop and chuyangchen-math/mathematical-research-notes. Different branches may have the same tip. The counts are a snapshot.

| Record | Scope |
| --- | --- |
| [Branch manifest](literature/branches.tsv) | Name, tip, observation time and default flag for each branch in the content scan |
| [Coverage](literature/coverage.tsv) | Per-repository counts of 620,074 Git blobs, including 613,196 text objects and 5,111 PDFs. Counts are summed across repositories. The last column counts primary hits only. |
| [Hit identifiers](literature/matches.tsv) | Six primary and 48 secondary matching blobs |
| [Filter replay](literature/replay.py) | Exact regexes and a local replay against a matching bare snapshot |
| [Additional path scan](literature/paths-only.tsv) | All 16 branch tips of miracleyacchi-lab/open-math-research. This separate scan checked file paths only, with selected content checks. |
| [GitHub queries](literature/search.tsv) | 26 code, issue and repository queries, including result counts and API incompleteness flags |

The two content scans enumerated the objects in shallow bare repositories whose branch tips were compared with the recorded refs. Text used UTF-8 decoding with invalid bytes ignored. PDFs used PyMuPDF text extraction without OCR. The scans skipped 1,763 other binary objects and four objects larger than 30,000,000 bytes. In the primary filter, two numeric strings happened to match a loose DOI pattern. Four other blobs concern the [first mode inside a Pascal limaçon](https://github.com/Vexpatrix/limacon-ground-state/tree/8c81212c45d23e29e21970b5e5701e18b0f29e39). The second scan broadened the search to capacity, Robin functions and related terms. It located problem catalogues, reviews and the other results described above.

The separate path search used variants of Loewner, biharmonic, clamped, Maz’ya, polyharmonic, capacitary, Hadamard, bilaplacian and the Li identifier. A [Loewner hit](https://github.com/miracleyacchi-lab/open-math-research/blob/bc1d81d8fc7d682cf829aa767a37f898dbeffad2/Friedland/Workstreams/RECT-SHARED/2026-12-09/loewner-normal-jet/PROOF.md) concerns matrix multipliers. A [biharmonic hit](https://github.com/miracleyacchi-lab/open-math-research/blob/bc1d81d8fc7d682cf829aa767a37f898dbeffad2/OtherProblems/CrystalComponents/Research/2026-12-17-cross-gap/PROOF.md) concerns a number-theoretic mean.

To replay one content scan, supply a bare, depth-one, all-branch snapshot with the recorded tips, no tags and no unrelated objects. For example, with PyMuPDF installed and such a snapshot at the indicated path, run

~~~sh
python literature/replay.py Vexpatrix/limacon-ground-state /path/to/bare-repository
~~~

The script checks the branch names, tip hashes, blob count and match identifiers. Current clones can differ as repositories change. Private work, deleted branches, full commit histories, image-only PDFs, omitted repositories and equivalent formulations using other terminology remain possible sources of earlier solutions.
