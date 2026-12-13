# Experimental manuscript

Read the [three-page guide](protocol-guide.pdf) for the trial procedure, its query budget and the cases that still require separate treatment. The [full manuscript](simpler-cubic.pdf) is the reference for [R1](../rubric/README.md). Later [proposals](../proposals/) are separate from this text.

## Finding an argument

| Question | Source |
|---|---|
| What does the protocol guarantee? | [Model](sections/prelim.tex) and [upper-bound architecture](sections/upper.tex) |
| What do the symbols and precision parameters mean? | [Glossary and interfaces](sections/app0.tex) |
| How does a recursive call proceed? | [Scales, payments and recursion](sections/app1.tex) |
| What happens at a direct entrance? | [Movable piece and placements](sections/app2.tex) |
| How do measured gaps survive a return? | [Precision and physical divisions](sections/app3.tex) |
| Where does the cubic bound come from? | [Counting queries](sections/app4.tex) |
| How are prices, payments and exchanges implemented? | [Physical primitives](sections/app5.tex) and [dense comparison graphs](sections/app6.tex) |

The [R1 index](../rubric/INDEX.md) links individual obligations to source lines. R1 pins seven source files by hash. Use a separate copy for revisions.

## Build from source

With a full TeX installation, run these commands from the repository root. The temporary copy keeps generated files and BibTeX changes out of the checkout.

```sh
work=$(mktemp -d)
cp -R manuscript "$work/"
cd "$work/manuscript"
pdflatex -halt-on-error main.tex
bibtex main
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error -jobname=protocol-guide guide.tex
```

The outputs are `main.pdf` and `protocol-guide.pdf`. The checked-in manuscript is named `simpler-cubic.pdf`. See [main.tex](main.tex), [refs.bib](refs.bib) and [guide.tex](guide.tex).

## Provenance

The contributors credited in the manuscript wrote the [upstream paper and Lean projects](https://github.com/YQL-Skorpion/cubic-EF-cake-cutting-slop/tree/7e35f195a8dedc1ef86242293a5941fb7af4c7f9). The experimental upper bound is an independent revision of that commit. Upstream formalizations do not verify it.

The [original patch](../archive/simpler-cubic.patch) uses upstream paths `latex/` and `research/`, now [manuscript/](./) and [checks/](../checks/). The [consistency test](../tests/test_rubric.py) checks all 13 patch entries.
