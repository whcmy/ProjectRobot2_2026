# Product Backlog and Acceptance Criteria

The classroom demo connects a camera decision to a physical LED digit. The table records the original acceptance criteria. The review below distinguishes the four delivered functions from additional checks that still need evidence.

| ID | Priority | User story | Acceptance evidence |
| --- | --- | --- | --- |
| R1 | Must | As a demonstrator, I want a vision-enabled micro:bit mini-car so that I can show how the camera and physical display work together. | Show the assembled chassis, micro:bit, camera, wiring and computer connection in the physical setup. |
| R2 | Must | As a developer, I want to send digits from Python so that I can confirm the LED display works before adding vision. | Show digits 1, 2 and 3 on the physical matrix and record the corresponding acknowledgements from Python. Demonstrate clear and a serial reconnect. |
| R3 | Must | As a volunteer, I want the system to display my session digit after a match so that I can see whether recognition succeeded. | Demonstrate distinct digits for enrolled volunteers. Clear the display on unknown, ambiguous or empty input. Capture the corresponding Python output. |
| R4 | Must | As a participant, I want biometric material handled locally so that the classroom demonstration exposes as little data as possible. | Demonstrate the hash step in the recognition path with a non-identifying status. Check that no face image, reference template or key was committed. |

## Release evidence

The vehicle review on 9 December 2026 confirmed all four core demonstrations. The video lasts 4 minutes 33 seconds. The six implementation tasks are counted separately from the four demonstrations.

| Story | Evidence and limits |
| --- | --- |
| R1 | The assembled vehicle produced a live image. The computer was used for a separate USB bench check. |
| R2 | A cycled through three upright digits after a 180-degree pattern correction. B restored camera control. Bench acknowledgements and clearing were recorded. A repeatable reconnect trial remains open. |
| R3 | Three session slots produced digits 1 to 3. Multiple-face handling is implemented. A controlled trial with unfamiliar participants and varied lighting remains open. |
| R4 | The K210 reported SHA-256 OK after three matching frames. Only a slot and status travel over UART. The README photograph includes a face on the display, so the original restriction on publishing face images was not met. The capture and publication of demonstration media require separate review. |

Assembly and manual digits came first because a known display result isolates wiring and orientation faults. Recognition then supplied the slot required by the final hashing step. The last four tasks closed together when the vehicle was available for acceptance checks. In a repeat sprint I would schedule a short board check at each review.

The privacy safeguards in R3 and R4 are project acceptance choices. The assignment requires distinct face-to-number behavior and face hashing.
