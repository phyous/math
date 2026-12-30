# Whole-zone test of the hyperkagome prediction

We started from the same twelve-site bond data as the [analytic checks](../study/README.md). Both copies of bonds.json are covered by the [source license](../study/SOURCE-LICENSE). This calculation uses neither the determinant formula nor the predicted planes. It diagonalizes each matrix and evaluates the velocity from the derivative of each bond in the computed eigenstate. This guards against a mistake in the reduction to four planes. An error in the original bond data could affect both paths.

We sampled 24 independently scrambled Sobol nets of 1,048,576 momenta each. Each net used the same points for every Gaussian width and both energies. Column T averages velocity squared over the three axes. F100, F110 and F111 average the absolute projection on the corresponding family of directions. The per-site normalization is 1/12 and each spin is counted separately. The two energies are paired by symmetry. The different widths are correlated.

To audit the 384 rows already collected, run the following in this directory.

~~~sh
python3 aggregate.py
~~~

To regenerate the three raw tables first, use a fresh copy. The last argument sets the worker count.

~~~sh
bash run.sh 20 0 8 8
bash run.sh 20 8 8 8
bash run.sh 20 16 8 8
python3 aggregate.py > output.txt
~~~

At width 0.0015625 the mean T was 0.00728449 against the predicted limit 0.00728707. Standard error across scrambles was 0.00000874. This measures sampling variation only. In particular, the absolute directional flux along [100] is still about 4% below its limiting value at this width. The analytic sheet calculation and its separate quadrature are essential for the angular law.
