# Devfreq

Registered device 1c00000.gpu; governor simple_ondemand. Available frequencies: 19200000, 216000000, 300000000, 375000000, 400000000, 450000000 Hz. Initial current/min frequency 19.2 MHz, max 450 MHz; 569 recorded transitions across the table.

Four startup warnings at 171.561694, 174.128188, 174.358096, 174.916360: Couldn't update frequency transition information. Historical source analysis traces this to transition-statistics frequency-table lookup after the target callback. It is not proof of failed GPU power programming; actual offending rounded frequency remains unresolved. Hardware rendering succeeds and no new kernel log message appeared in the captured test window.

Classification RELEVANT / NONBLOCKING. Do not overclock or tune governor/OPPs before a separately scoped longer correctness/stability test. Historical interpretation and caveats preserved in raw/history/HISTORICAL_GPU_DEVFREQ_ANALYSIS.md.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).
