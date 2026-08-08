# Dataset provenance

`AAP-SLAM-v3.ipynb` uses the EuRoC MAV Machine Hall sequences `MH_01_easy`, `MH_02_easy`, and `MH_03_medium` in ASL dataset format.

Primary dataset record:

- ETH Research Collection: https://www.research-collection.ethz.ch/entities/researchdata/bcaf173e-5dac-484b-bc37-faf97a594f1f

The August 8, 2026 rerun used the `machine_hall.zip` mirror from:

- https://huggingface.co/datasets/GlowBond/EuRoC_MAV_Dataset/resolve/main/machine_hall.zip
- Archive size: `12,683,729,426` bytes
- SHA-256 / Hugging Face LFS object ID: `5ed7d07903f8d19b6c8808e2ae8a0872b281f6e34ef5497023b8ac58c3de0f6f`

After extraction, set `EUROC_MACHINE_HALL_ROOT` to a directory with this layout:

```text
MH_01_easy/mav0/
MH_02_easy/mav0/
MH_03_medium/mav0/
```

The dataset is not committed to this repository.
