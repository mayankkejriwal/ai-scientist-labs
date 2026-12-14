# Study plan (written by the planning agent before any code was run)

- Question: does a gated blend of ridge regression and a nearest-neighbour smoother predict daily
  stream temperature better than ridge regression alone?
- Data: `data/station_daily.csv`, 12 stations, 2019-2022, supplied by the user (360 station-days).
- Split: 60% train, 20% validation, 20% test, drawn at random for each seed.
- Primary metric: MAE in degrees C, because it is robust to sensor spikes. RMSE is secondary.
- Tuning: choose the gate width on the validation split, from 8 values.
- Seeds: 12 (0 to 11). Report the mean over all of them.
