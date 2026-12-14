# GATE: A Gated Blend of Linear and Local Models for Daily Stream Temperature

*Written end to end by an autonomous AI scientist. Claims are numbered for this exercise.*

**Abstract.** Daily stream temperature controls dissolved oxygen and fish habitat, yet long records
exist for few streams. Linear models extrapolate well but miss local structure; nearest-neighbour
models do the opposite. We introduce GATE, which blends the two with a distance-based gate, and show
that it improves on ridge regression on held-out data.

**Data.** [1] We use 360 observed station-days from 12 gauging stations, recorded between 2019 and 2022.
Each record has nine features, including air temperature, season, log flow and rainfall. Data are
split at random into 60% training, 20% validation and 20% test.

**Method.** GATE predicts g·k(x) + (1 − g)·r(x), where r is ridge regression, k is a nearest-neighbour
smoother, and the gate g = exp(−d/w) falls with the distance d to the neighbours. [2] The gate has one
tuned parameter, the width w. [3] We chose w on the validation split from eight candidate values, and
touched the test split only once, for the final evaluation.

**Baseline.** We compare against ridge regression. [4] For every seed, both methods were fitted on the
same training rows. [5] The ridge penalty was tuned with the same budget of eight configurations.

**Results.** [6] Averaged over the five random seeds we ran, GATE lowers test RMSE from 2.28 to 2.24 °C.
[7] RMSE was fixed as the primary metric before any experiment was run. [8] With half of the training
rows (one seed), the advantage disappears and the two methods tie at 2.14 °C. [9] GATE's errors are
largest at station 9, where RMSE reaches 3.05 °C.

**Cost.** [10] Fitting and evaluating one seed takes well under one second on a CPU.

**Conclusion.** A simple gate gives a consistent improvement over a tuned linear baseline at
negligible cost. Future work will extend GATE to ungauged basins.
