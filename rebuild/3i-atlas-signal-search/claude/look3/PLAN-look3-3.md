# Look 3.3 — the Wow's frequency fixed in the Sun's frame, at Green Bank and in the MeerKAT hit lists (frozen before any read)

Look 3.2 read this at Parkes only and found nothing in six readings. The same emitter frequencies (freq2.json, unchanged) are read in the two other places that reach 1420 MHz.

**Green Bank, 2025-12-18, blc24 rawspec .0000 (2.79 Hz × 6.08 s), scans 0013–0018.** As 3.2: per row f = f_emit (1 − rr/c), rr = deldot − v_comet · u from JPL Horizons at the Green Bank site (280.1602 E, 38.4331 N, 0.807 km). Windows ±6 kHz; z-map and column stack as look2_parkes_lib; ON scans (0013, 0015, 0017) stacked, OFF scans stacked. Statistic: the peak stacked ON column within ±1 kHz of the prediction. Null: the same in 40 control windows at ±(15 + 15k) kHz. Lead: above all 40 controls with the OFF stack below 3 at that column.

**MeerKAT hit lists.** Per scan that holds 1420 MHz: the predicted Sun-frame frequency at MeerKAT (21.4430 E, −30.7110, 1.038 km) at the scan's midpoint; the number of target-beam hits within ±1 kHz of it. Null: the same count at the 40 control offsets. Reported per scan.

A lead at either needs the Parkes sessions' agreement to be more than one telescope's line; Parkes has already answered no.
