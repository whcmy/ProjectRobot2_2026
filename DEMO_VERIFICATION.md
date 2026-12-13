# Physical verification on the Tiny:bit Pro

The four checkpoints below follow the [presentation](https://www.bilibili.com/video/BV1aBCyzTE3t/). Page references point to the submitted technical report.

| Demo | Operator action | Observed result | Video | Report |
| --- | --- | --- | --- | --- |
| 1. Assembly | Power on the assembled vehicle. | The K210 shows the live scene. The fresh session reads WAITING FOR MATCH and 0/3 in the full photograph (IMG_2983.JPG). | 00:48 | p. 6, Fig. 2 |
| 2. LED matrix | Press A three times, pausing at each digit. Press B once. | The matrix displays upright digits 1, 2 and 3. B restores camera control. | 01:18 | p. 7, Fig. 3 |
| 3. Recognition | Enrol each participant once using K1, then ask them to return without pressing K1. | The counter advances from 1/3 to 3/3. Returning participants produce distinct digits. | 01:55 | pp. 8 and 16, Figs. 4 and 8 |
| 4. Face hashing | Keep a single returning face in view for three consecutive matches. | The K210 displays the selected number and SHA-256 OK. The matrix shows the same number. | 02:34 | pp. 9 and 16, Figs. 5 and 8 |

## Returning participants

The close views in Figure 5 show the hash status. The full frames in Figure 8 show the LCD and the corresponding LED digit together.

| Camera status | Matrix | Recording |
| --- | --- | --- |
| TX 1 · SHA-256 OK | 1 | IMG_2953.MP4 |
| TX 2 · SHA-256 OK | 2 | IMG_2952.MP4 |
| TX 3 · SHA-256 OK | 3 | IMG_2951.MP4 |

## USB test

I sent known packets from a computer to the physical micro:bit. It returned TINYBIT READY, displayed digits 1, 2 and 3 and cleared the matrix on both a no-match packet and an idle link. This check isolated the display and serial decoder before the live camera test. See the [USB transcript](https://github.com/whcmy/ProjectRobot2_2026/blob/main/microbit-bench-result.txt) and [button test](https://github.com/whcmy/ProjectRobot2_2026/blob/main/demo2-buttons-evidence.txt).
