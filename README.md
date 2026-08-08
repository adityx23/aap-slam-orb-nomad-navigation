# AAP SLAM Evaluation Notebooks

Executed notebooks covering stereo visual-inertial odometry, ORB frame-to-map SLAM, sparse mapping, loop-closure experiments, topological mapping, and NoMaD-compatible navigation on EuRoC MAV sequences.

## Notebook index

| Notebook | Scope | Recorded result |
|---|---|---|
| `AAP-SLAM-v3.ipynb` | LK/stereo VO, IMU guidance, bundle adjustment, loop closure, sparse mapping, and multi-sequence evaluation | 0.0304 m ATE on a 200-frame tightly coupled run; 0.2364 m on the 3,630-frame MH_01 benchmark run |
| `AAP_ORB_NoMad.ipynb` | ORB frame-to-map SLAM, topological graph, and navigation using a local `nomad.pth` checkpoint | 0.9002 m SLAM ATE over 3,630 frames; 244 graph nodes; 2.9316 m navigation ATE |
| `AAP-SLAM-ORB_Architecture.ipynb` | Alternate architecture run with the documented lightweight navigation fallback | 0.9002 m SLAM ATE; 2.9315 m fallback-navigation ATE |

The results above describe different pipelines and evaluation windows. In particular, the 0.0304 m result is a selected 200-frame experiment and should not be interpreted as full-sequence performance.

## ORB frame-to-map run

The ORB notebook detects up to 1,000 features per frame, recovers stereo depth, tracks a persistent landmark map using frame-to-map PnP, and subsamples 730 keyframes into a 244-node topological graph.

![ORB stereo frontend](media/orb-stereo-frontend.png)

| Metric | Result |
|---|---:|
| SLAM ATE RMSE | 0.9002 m |
| SLAM mean ATE | 0.8283 m |
| Evaluated frames | 3,630 |
| Keyframes | 730 |
| Topological nodes | 244 |
| Navigation ATE RMSE | 2.9316 m |
| Navigation mean ATE | 2.0196 m |

![Final SLAM and navigation evaluation](media/final-evaluation.png)

For the real-weight ORB run, set `NOMAD_MODEL_WEIGHTS` to a compatible `nomad.pth` checkpoint. The architecture notebook also accepts `VINT_REPO` for an external Visual Navigation Transformer checkout and remains available to document the earlier `LightNoMaD` fallback run.

## SLAM v3 result scope

`AAP-SLAM-v3.ipynb` was rerun end-to-end from a fresh kernel on August 8, 2026. All 29 cells completed without an error output. The rerun produced three complementary result scopes.

### Scoped tightly coupled run

The 200-frame experiment over frames 50–249 improves aligned ATE from 0.1924 m to 0.0304 m, an 84.2% reduction. All 200 frames used IMU-guided tracking and the run recorded no pose-estimation failures.

![Fresh 200-frame tightly coupled evaluation](media/slam-v3-short-window.png)

### Full-sequence benchmark

The benchmark pipeline evaluates three EuRoC Machine Hall sequences:

| Sequence | Frames | ATE RMSE | RPE translation at 1 s | RPE rotation at 1 s |
|---|---:|---:|---:|---:|
| MH_01_easy | 3,630 | 0.2364 m | 0.5010 m/s | 11.4000 °/s |
| MH_02_easy | 2,988 | 0.1690 m | 0.4989 m/s | 10.7568 °/s |
| MH_03_medium | 2,648 | 0.3405 m | 1.3106 m/s | 18.3889 °/s |
| **Mean** | — | **0.2486 m** | **0.7701 m/s** | **13.5152 °/s** |

![Fresh EuRoC multi-sequence benchmark](media/slam-v3-multisequence.png)

### Full-sequence loop-closure experiment

The loop-closure cell detects 65 candidate loop edges across 363 keyframes, but its graph optimization reduces the internal graph cost while worsening aligned trajectory error. MH_01 ATE increases from 0.2317 m to 0.3300 m (+42.4%). This is retained as a negative result: a lower pose-graph objective does not guarantee better global accuracy when loop constraints are insufficiently validated or weighted.

![Fresh full-sequence loop-closure negative result](media/slam-v3-loop-closure.png)

## Reproduction notes

- Download the EuRoC MAV MH_01_easy, MH_02_easy, and MH_03_medium sequences separately.
- Set `EUROC_MACHINE_HALL_ROOT` to a directory containing `MH_01_easy/mav0`, `MH_02_easy/mav0`, and `MH_03_medium/mav0`. Without the environment variable, the notebook looks under `datasets/euroc-machine-hall` relative to its working directory.
- For real-weight navigation, set `MODEL_WEIGHTS` to a compatible `nomad.pth` checkpoint.
- Install the Python packages in `requirements.txt` and run notebooks from a fresh kernel in order.
- For the exact SLAM-v3 rerun environment, use `requirements-lock-slam-v3.txt`; dataset sources and the mirror checksum are recorded in `DATASET.md`.
- Embedded outputs are retained as evidence of the recorded runs; they are not a guarantee that unpinned future dependency versions will reproduce identical values.

## Repository contents

```text
.
├── AAP-SLAM-v3.ipynb
├── AAP-SLAM-ORB_Architecture.ipynb
├── AAP_ORB_NoMad.ipynb
├── media/
├── requirements.txt
└── README.md
```

## Technical focus

Stereo vision · LK optical flow · ORB descriptors · PnP · IMU preintegration · bundle adjustment · loop closure · sparse mapping · topological navigation · Python · OpenCV · SciPy · PyTorch
