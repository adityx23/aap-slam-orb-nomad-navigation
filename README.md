# AAP-SLAM-ORB + NoMaD Topological Navigation

An experimental perception-to-navigation pipeline that builds an ORB-based stereo landmark map on EuRoC MH_01_easy, converts SLAM keyframes into a topological graph, and evaluates goal-conditioned navigation over that graph.

![Final SLAM and navigation evaluation](media/final-evaluation.png)

## Project at a glance

| Area | Implementation |
|---|---|
| Dataset | EuRoC MAV MH_01_easy |
| Visual frontend | Rectified stereo ORB matching and depth recovery |
| Tracking | Frame-to-map PnP with persistent 3D landmarks |
| Mapping | Keyframe-based landmark map and topological graph |
| Navigation | NoMaD-compatible goal-conditioned rollout with LightNoMaD fallback |
| Evaluation | Aligned ATE, topological hops, trajectory comparison |

## Pipeline

```mermaid
flowchart LR
    S["Stereo frames"] --> O["ORB matching"]
    O --> D["Stereo depth"]
    D --> T["Frame-to-map PnP"]
    T --> L["Landmark map"]
    L --> G["244-node topological graph"]
    G --> N["Goal-conditioned navigation"]
    N --> E["Trajectory and ATE evaluation"]
```

## Stereo frontend

The notebook detects up to 1,000 ORB features per frame, validates rectified stereo correspondences, and triangulates depth. Its setup check found 98 stereo matches with a mean vertical epipolar error of 0.332 px.

![ORB stereo frontend](media/orb-stereo-frontend.png)

## Frame-to-map SLAM

The mapping stage processes 3,630 frames and maintains a persistent landmark map. The aligned SLAM trajectory achieved:

| Metric | Result |
|---|---:|
| ATE RMSE | 0.9002 m |
| Mean ATE | 0.8283 m |
| Keyframes | 730 |
| Evaluated frames | 3,630 |

![Frame-to-map tracking evaluation](media/frame-to-map-evaluation.png)

## Topological navigation

Keyframes are subsampled into a graph of 244 nodes and 396 edges. The orange path below illustrates graph traversal between selected nodes.

![Topological graph](media/topological-graph.png)

The attached run evaluates a 354-step navigation rollout:

| Metric | Result |
|---|---:|
| Navigation ATE RMSE | 2.9293 m |
| Navigation mean ATE | 2.0164 m |
| Average hops to goal | 27.4 |
| Minimum hops reached | 1 |

The notebook could not import the full NoMaD package in its recorded runtime and therefore used its documented `LightNoMaD` fallback. These navigation numbers evaluate the fallback path, not a pretrained NoMaD checkpoint; the SLAM results are the stronger validated component.

## Repository contents

```text
.
├── AAP_ORB_NoMad.ipynb
├── media/
│   ├── orb-stereo-frontend.png
│   ├── frame-to-map-evaluation.png
│   ├── topological-graph.png
│   └── final-evaluation.png
├── requirements.txt
└── README.md
```

The notebook is preserved with its embedded outputs so the recorded pipeline behavior and evaluation figures can be reviewed directly.

## Technical focus

Stereo vision · ORB descriptors · PnP pose estimation · landmark management · trajectory alignment · topological mapping · goal-conditioned navigation · Python · OpenCV · PyTorch

