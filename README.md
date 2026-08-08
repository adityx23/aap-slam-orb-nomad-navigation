# AAP SLAM Evaluation Notebooks

Executed notebooks covering stereo visual-inertial odometry, ORB frame-to-map SLAM, sparse mapping, loop-closure experiments, topological mapping, and NoMaD-compatible navigation on EuRoC MAV sequences.

## Notebook index

| Notebook | Scope | Recorded result |
|---|---|---|
| `AAP-SLAM-v3.ipynb` | LK/stereo VO, IMU guidance, bundle adjustment, loop closure, sparse mapping, and multi-sequence evaluation | 0.0305 m ATE on a 200-frame tightly coupled run; approximately 0.23 m on the full 3,630-frame MH_01 run |
| `AAP_ORB_NoMad.ipynb` | ORB frame-to-map SLAM, topological graph, and navigation using a local `nomad.pth` checkpoint | 0.9002 m SLAM ATE over 3,630 frames; 244 graph nodes; 2.9316 m navigation ATE |
| `AAP-SLAM-ORB_Architecture.ipynb` | Alternate architecture run with the documented lightweight navigation fallback | 0.9002 m SLAM ATE; 2.9315 m fallback-navigation ATE |

The results above describe different pipelines and evaluation windows. In particular, the 0.0305 m result is a selected 200-frame experiment and should not be interpreted as full-sequence performance.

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

The supplied ORB notebook loads `nomad.pth` from a machine-local path. Reproduction therefore requires obtaining compatible weights and updating `MODEL_WEIGHTS`. The architecture notebook remains available to document the earlier `LightNoMaD` fallback run.

## SLAM v3 result scope

`AAP-SLAM-v3.ipynb` contains both short-window development experiments and full-sequence evaluation. Its recorded 200-frame tightly coupled run improves aligned ATE from 0.1924 m to 0.0305 m. The full MH_01 evaluation is approximately 0.23 m ATE, while the recorded full-sequence loop-closure experiment increases ATE from 0.2451 m to 0.3125 m. These outcomes are retained to show both successful and unsuccessful optimization experiments.

## Reproduction notes

- Download the EuRoC MAV sequences separately.
- Replace the machine-specific `DATASET_PATH` values in the notebooks.
- For real-weight navigation, set `MODEL_WEIGHTS` to a compatible `nomad.pth` checkpoint.
- Install the Python packages in `requirements.txt` and run notebooks from a fresh kernel in order.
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
