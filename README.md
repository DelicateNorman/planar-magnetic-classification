# PC-90353 | Polynomial integrals of planar magnetic motion with finite spectrum

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal solver contributions (50% each), including supervision and computing resources.

A field on a disk with finitely many distinct nonzero, possibly complex, Laplacian eigenvalues admits an independent all-speed polynomial integral exactly in the symmetry case or the matched Cartesian case. This is a classification of **existence**. It makes no general assertion for zero modes, repeated spectral roots or one prescribed energy.

[Read the 19-page proof](proof.pdf) · [continuous Markdown](submission/proof.md) · [theorem](result.md) · [audit](audit.md) · [sources](sources.md)

* [PC-90353](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90353) and our [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/3272) concern two positive eigenvalues. [Denis Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/3475) proved the finite positive-spectrum case. We use his contour method and the quotient from [our review](https://github.com/OpenRSI-Foundation/physics-commons/issues/3481). The Cartesian examples are classical.
* The new support test and exclusion of polynomial factors are in [§7](collinear.md) and [§8](factors.md). For unrestricted germs, see the [exponent choice](endspace.md), [quotient](quotient.md), [separation](choice.md), [grouped amplitudes](grouping.md) and [circle test](split.md).
* In particular the field $\cosh x+\cos y$ has an independent quadratic integral, but $\cosh x+\cos(2y)$ has no independent polynomial integral of any finite degree.

## Reproduction

Run in the repository root with Python 3.12.3, SymPy 1.14.0 and mpmath 1.3.0; leave Python assertions enabled.

```sh
python3 -B submission/verify.py
python3 -B angles.py
python3 -B audit.py
```

Compare with [exact checks](check_output.txt), [jet and phase tests](angles_output.txt) and [quadrature output](audit_output.txt). This is an expert-review problem. The scripts check identities and selected asymptotic examples, not the general theorem. To regenerate the combined text and PDF from the 19 sections run `python3 -B render.py` with Pandoc and pdfLaTeX (including newtxtext) installed. The PDF metadata may change.

OpenAI Codex (gpt-6.3-astra xhigh) was used for research, analysis, programming, verification and writing. See the [research record](log.md) and [selected technical tool excerpts](trace/actions.jsonl). These are dated selections, not a full session export. Paths are shortened and excerpts may reflect earlier drafts. Earlier work is linked above.

Original text and data: CC BY 4.0. Original code: Apache-2.0. Referenced works retain their own terms.
