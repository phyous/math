# Fixed checkpoint plan, 30 December 2026, 16:25 UTC

The small pilot compared the finite and infinite collision laws at N = 12, 16, 24, 32, 64, 100, 128, 180, 256, 512 and 1024. We have already seen those results. They suggested that smoother terms may obscure a single pair of zeros.

Here we hold the geometry at 3/8 of one opening width away from opposite, count T=N^2 bounces, use the invariant collision ensemble and set q(N) equal to its normalized score minus 24/55 and minus 692/(9075 N). For the primary check use the signed scaled quantity N^1.5 [64 q(8N) - 48 q(4N) + 12 q(2N) - q(N)]. This is dilation by 2, multiplied by 4 and differenced, three times. It removes N^-2 times any quadratic in log N or any such terms multiplied by period-one functions of log2 N. This choice targets the smooth terms and parity factor at Re(s)=-1. For comparison also report the undifferenced N^1.5 q(N).

For each test separately take every integer phase index with the nearest integer N to exp((index*pi-arg R)/gamma) between 2048 and 262144 inclusive. R is the computed first-zero normalized residue, multiplied by (2^rho-1)^3 for the primary check only. Predicted sign is positive for even index and negative for odd. Include every point, including failures. Label intervals containing zero inconclusive. Also retain enclosures for the pilot grid as controls. No assumption that this single pair dominates. These are deterministic checks on a model. There is no statistical p-value or observational detection claim.

Before the larger calculation the input list was saved in test_plan.csv. This is an internal dated analysis plan, with no third party registration.
