# Checking the transport result

[Paper](paper/paper.pdf) · [Source](paper/paper.tex) · [Analytic checks](crystal/study/README.md) · [Direct computation](crystal/direct/README.md)

The paper gives the current derivation. Supplementary working notes and numerical checks use the same 12-site unit cell. Both copies of bonds.json come from Bryan Nasr and are distributed under the [original MIT license](crystal/study/SOURCE-LICENSE).

Use a fresh copy with Python 3, uv and Tectonic. Run the following from this directory. The scripts have inline dependency lists. The last two steps regenerate the plots and typeset the paper.

~~~sh
(cd crystal/study && for f in verify center filling cusp; do uv run --python 3.12 "$f.py" || exit 1; done)
(cd crystal/direct && python3 aggregate.py)
(cd paper && uv run --python 3.12 figures.py && tectonic paper.tex)
~~~

The second command summarizes the included data. To repeat all 25,165,824 samples, follow the [raw data instructions](crystal/direct/README.md) first. At the narrowest energy width the mean is 0.00728449. The predicted limiting value is ln(4/3)/(4π²), about 0.00728707. Sampling variation and finite width both matter. These checks cannot establish the proof or priority.
