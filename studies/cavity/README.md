# Stress test for a disk detector

Requirements are a C++17 compiler, Python 3.12 and uv. Work from a copy of this folder and keep assertions enabled. The compiled library is never distributed. Use these commands on macOS or Linux.

    c++ -O3 -std=c++17 -shared -fPIC bessel.cpp -o bessel.so
    export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
    uv run --python 3.12 rebuild.py
    uv run --python 3.12 rebuild.py --holdout
    uv run --python 3.12 detector.py
    uv run --python 3.12 detector.py --holdout
    uv run --python 3.12 controls.py

The last three commands use the included coefficients if you skip the first two Python commands. They overwrite their CSV outputs. Minor differences in eigenvalues near zero are expected with different libraries. The published tables use 64-bit arithmetic with longer Taylor intermediates where supported. This is numerical evidence, without a validated rounding enclosure.

## Data and methods

* The two seed files carry only spectral parameters, indices, parity and labels from The L-functions and Modular Forms Database, https://www.lmfdb.org/api/maass_rigor/?level=i1&_format=json (level 1, sampled 30 December 2026). Each clustered selection uses three even and three odd forms. Seeds are converted to double. We found the spread frequencies by searching for a small singular value near equally spaced targets with matching parity. See rebuild.py for the fixed targets and tolerances. We computed the Fourier coefficients in this folder ourselves.
* modes.py fits coefficients by a Hejhal-style automorphy system. The symmetry convention is 0 for cosine and 1 for sine. bessel.cpp works backward by Taylor expansions of the modified Bessel equation, starting in the decaying region. The overall normalization is common to all arguments for each order. The numerical tail at x >= t + 150 is discarded. controls.py compares this approximation to mpmath at 55 digits with a single normalization per frequency, including points near the turning point. This tests shape on the part of the profile carrying energy. It is not a relative accuracy test far into the tail.
* coefficients.csv and its second-sample counterpart have one row per mode. The varying-length list after the first four columns begins at the n=1 coefficient, normalized to one. detector.py separately normalizes the waves to probability area, verifies global orthogonality, and averages their outer products over projected disks. Points have the uniform area law because (x,1/y) is uniform in its allowed region. centers.csv and holdout-centers.csv preserve row order and the zero-based identifier used by detectors.csv.
* Each individual detector row contains the smallest and largest eigenvalues, the operator error, squared Frobenius error, squared off-diagonal mass, and mean of the six individual intensities. The minimum can be a tiny negative number in floating point. summary.csv aggregates these rows. The geometry, error metrics and limitations are in note.md.
* controls.py rechecks all centers at radius 0.10 by integration in a Euclidean disk with hyperbolic density, using more nodes and a different angular phase. The first integration uses hyperbolic polar coordinates. Both use the same eigenfunctions. The checks files include the second result, the minimum over the six solo tests and the minimum over all tested radii at least 0.10. The second wave set is a replication chosen in this investigation, not a blinded external trial.

No parameters of the conditional estimate were inferred by fitting the numerical samples.
