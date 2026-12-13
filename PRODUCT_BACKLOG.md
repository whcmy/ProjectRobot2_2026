# Product backlog and sprint review

The classroom exercise connects a camera decision to a visible number on the robot. All four demonstrations ran on the assembled Tiny:bit Pro.

[Watch the final presentation](https://www.bilibili.com/video/BV1aBCyzTE3t/) · 5 min 03 s

## User stories and acceptance results

| Story | User goal | Acceptance check | Observed result | Video |
| --- | --- | --- | --- | --- |
| R1 · Assembly | As an instructor, I want a live view so that I can position the kit. | Power the assembled car and observe the K210 display. | The camera showed the scene in front of the vehicle. | 00:48 |
| R2 · Digits | As a learner, I want to test the LED matrix before using the camera. | Press A three times, then B. | The matrix showed upright digits 1, 2 and 3. B restored camera control. | 01:18 |
| R3 · Recognition | As a participant, I want to recognise my session number on a return visit. | Enrol each participant once with K1. Return in order without using K1. | Three feature vectors mapped to three distinct digits. | 01:55 |
| R4 · Hashing | As an instructor, I want to show when the camera has hashed a recognised face. | Hold one match for three frames and read the LCD and matrix. | The K210 reported SHA-256 OK and sent the slot and a status flag over UART. | 02:34 |

## Priorities and iteration

Assembly supplied the live input. Manual mode isolated the display, which let me correct its orientation before testing the face-to-digit mapping. Recognition then supplied the matched crop for hashing. The final review covered six implementation tasks across the four stories.

## Next iteration

The next classroom trial would compare lighting conditions and repeat the serial reconnect check. A teaching kit would offer manual mode to anyone who prefers to leave the camera off. The demonstration media show participants on the LCD, so permission for publication belongs in the recording checklist.

[Original backlog and review](https://github.com/whcmy/ProjectRobot2_2026/blob/50fdc22361b2f497fa804fb3940942f9697c9728/PRODUCT_BACKLOG.md)
