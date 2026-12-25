# Loewner’s exterior clamped plate conjecture

**Letian Cheng · 25 December 2026 · AI-assisted research draft**

[Six-page paper](output/pdf/paper.pdf) · [Proof audit](AUDIT.md) · [Literature and priority search](LITERATURE.md) · [Symbolic checks](verify.py)

Charles Loewner wrote in [1953, p. 433](https://msp.org/pjm/1953/3-2/pjm-v3-n2-p11-p.pdf#page=18) that

> We conjecture that, for the exterior of a convex curve and pole at infinity, Γ is positive.

A plate clamped along a curve has zero displacement and zero slope there. For a bounded plate even an elliptical boundary can allow the response to a point load to change sign. Loewner asked what happens on the **outside** of the curve, with a specific normalization at infinity. This draft proposes an affirmative answer for every convex body in the plane, including those with corners.

## Result

Write $K$ for a compact convex body, $\Gamma$ for the exterior clamped biharmonic Green function with pole at infinity and $h=\Delta\Gamma$. At every exterior point the proposed theorem gives

$$
\Gamma(x)>0,\qquad h(x)>0,\qquad x-\frac{2\nabla\Gamma(x)}{h(x)}\in K .
$$

In particular, the response increases strictly on every ray perpendicular to a supporting line and directed away from the body. The proof covers all dimensions $d\ge2$ with the normalizations in Section 2. In the plane the zero extension is continuously differentiable at every boundary point.

## Why the proof works

Loewner already supplied the auxiliary harmonic function

$$
V_n(x)=(n\cdot x-\max_{q\in K}n\cdot q)\,h(x)-2\partial_n\Gamma(x).
$$

Start at the disk and deform it through smooth convex bodies. If the boundary minimum of $h$ first reached zero at $p$, take the supporting normal $n$ there, pointing into the exterior. The function $V_n$ would be nonpositive with a maximum at $p$. Clamping forces $\partial_n V_n(p)=-h(p)=0$. The Hopf lemma forces the same derivative to be strictly negative. Section 3 excludes the constant case, including a flat contact face. Section 4 justifies the deformation and the limit to nonsmooth bodies.

## Higher-dimensional consequence

For every compact convex set $F$ of positive biharmonic capacity in $d\ge5$, including lower-dimensional sets, the equality-constrained capacitary potential satisfies

$$
0<U_F(x)<1,\qquad -\Delta U_F(x)>0\qquad (x\notin F).
$$

The range is sharp even for balls. This gives a convex case of [Maz’ya’s Problem 34](https://doi.org/10.1007/s00020-018-2460-8). For general compact sets, [Li’s preprint](https://arxiv.org/abs/2611.39554) constructs examples exceeding 2 in dimensions at least nine. No claim about the unrestricted problem, bounded plates or arbitrary pole locations is intended.

## Verification and status

This is an unconditional proof proposal. It has received no independent referee report. The searches recorded here are limited and do not establish priority. The computer checks cover selected identities. The general proof is analytic.

With Python 3, install SymPy for the checks. Building the paper also uses PyMuPDF, pypdf, ReportLab and a LaTeX installation with pdfLaTeX, Latin Modern and the standard AMS packages.

~~~sh
python verify.py
python build.py
~~~

The build regenerates the two vector figures, compiles the [source](paper.tex) twice and checks the page bounds, bookmarks and links. The working files stay under `tmp/`.

AI assistance was used in the proof search, derivation, literature checks, symbolic verification and writing.
