# ProjectRobot2 2026

**Vision-enabled Tiny:bit Pro with physical digit feedback and on-device face hashing**

Semester 5 Internet of Things project · Nanjing University of Information Science and Technology

<p align="center"><img src="docs/images/IMG_2953_still.JPG" width="330" alt="Assembled Tiny:bit Pro with a live K210 face match and a lit micro:bit LED matrix"></p>

<p align="center"><em>Live demonstration of a K210 face match and its corresponding micro:bit display output.</em></p>

## Physical demonstrations

[Watch the presentation on Bilibili](https://www.bilibili.com/video/BV1aBCyzTE3t/) · 5 min 03 s

[Demo chapters and results](PRODUCT_BACKLOG.md) · [Excel burndown](Scrum%20Burndown.xlsx) · [USB output](microbit-bench-result.txt)

| Demo | What to watch for |
| --- | --- |
| Build the robot | The assembled chassis powers the micro:bit and K210, and the K210 screen shows the live camera view. |
| Display digits | Micro:bit button A advances the 5 × 5 matrix through 1, 2 and 3. Button B returns to camera mode. |
| Recognize faces | K1 enrols participants for the current session. A matched face triggers its assigned digit. |
| Protect face data | The K210 computes SHA-256 on the accepted face crop and displays `SHA-256 OK`. The micro:bit receives the match number and status. |

## Hardware and source

The K210 handles camera frames, session enrolment, recognition and hashing. After three consecutive matches to the same slot, it hashes a 32 × 32 grayscale crop. The micro:bit receives the chosen slot and the hash status over the vehicle’s 115200-baud UART.

```mermaid
flowchart LR
    camera["K210 camera"] --> match["Match an enrolled face"]
    match -->|Three consecutive matches| digest["Compute SHA-256"]
    digest --> lcd["K210 screen: hash status"]
    digest -->|Slot and status over UART| board["micro:bit"]
    board --> matrix["LED matrix: digit 1, 2 or 3"]
```

### Button controls

K1 enrols a face on the camera. A and B are on the micro:bit and control what the matrix displays.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Vision
    Vision --> One: A
    One --> Two: A
    Two --> Three: A
    Three --> One: A
    One --> Vision: B
    Two --> Vision: B
    Three --> Vision: B
```

| File | Purpose |
| --- | --- |
| [`tinybit_vision_main.py`](tinybit_vision_main.py) | Vehicle micro:bit program and button controls |
| [`k210_prepare.py`](k210_prepare.py) | Builds the camera program from Yahboom’s facial-recognition example |
| [`monitor_k210.py`](monitor_k210.py) | Reads micro:bit diagnostic output through a USB-to-TTL adapter |
| [`HARDWARE_SETUP.md`](HARDWARE_SETUP.md) | Deployment steps and bench procedure |
| [`DEMO_VERIFICATION.md`](DEMO_VERIFICATION.md) | Physical acceptance results and evidence references |

## Scrum and integration

| Role | Branch | Deliverable |
| --- | --- | --- |
| Product Owner | [`product-owner`](https://github.com/whcmy/ProjectRobot2_2026/tree/product-owner) | [Product backlog](PRODUCT_BACKLOG.md) |
| Scrum Master | [`scrum-master`](https://github.com/whcmy/ProjectRobot2_2026/tree/scrum-master) | [Sprint plan](SPRINT_PLAN.md) and [six-task burndown data](burndown.csv) |
| Developer | [`developer`](https://github.com/whcmy/ProjectRobot2_2026/tree/developer) | Vehicle code, setup instructions and verification record |

`main` integrates the three role branches. The branches remain available for inspection.
