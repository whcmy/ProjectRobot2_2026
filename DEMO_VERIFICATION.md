# Physical Demo Verification

| Demo | Observed on the assembled vehicle | Evidence reference |
| --- | --- | --- |
| 1. Build the robot | The powered K210 displayed a live camera view on the assembled chassis. | `IMG_2945.JPG` and the opening of `IMG_2946.MP4` |
| 2. Display digits | Button A advanced the physical matrix through upright 1, 2 and 3. Button B returned it to camera mode. | Operator confirmation on the car and button sequence in `IMG_2946.MP4` |
| 3. Recognize faces | The K210 matched enrolled participants in turn. The screen reported the matched slot and the micro:bit displayed the linked digit. | `IMG_2949.MP4`, `IMG_2951.MP4`, `IMG_2952.MP4` and `IMG_2953.MP4` |
| 4. Protect face data | The K210 reported `SHA-256 OK` with the matched number while the micro:bit showed the corresponding digit. | `IMG_2953.MP4` around 00:03.16 and `IMG_2953_still.JPG` |

The separate USB bench run used host-provided test packets. The physical micro:bit returned `TINYBIT READY`, acknowledged digits 1, 2 and 3, cleared on a no-match packet and cleared after incoming UART traffic stopped. The live K210 screen supplied the on-camera hashing evidence for Demo 4.
