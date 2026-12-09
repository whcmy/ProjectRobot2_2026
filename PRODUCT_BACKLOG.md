# Product Backlog and Acceptance Criteria

The classroom demo must show how a camera-based decision drives the LED matrix on a physical micro:bit mini-car. Each acceptance item below is currently open for final verification.

| ID | Priority | User story | Acceptance evidence |
| --- | --- | --- | --- |
| R1 | Must | As a demonstrator, I want a vision-enabled micro:bit mini-car so that I can show how the camera and physical display work together. | Show the assembled chassis, micro:bit, camera, wiring and computer connection in the physical setup. |
| R2 | Must | As a developer, I want to send digits from Python so that I can confirm the LED display works before adding vision. | Show digits 1, 2 and 3 on the physical matrix and record the corresponding acknowledgements from Python. Demonstrate clear and a serial reconnect. |
| R3 | Must | As a volunteer, I want the system to display my session digit after a match so that I can see whether recognition succeeded. | Demonstrate distinct digits for enrolled volunteers. Clear the display on unknown, ambiguous or empty input. Capture the corresponding Python output. |
| R4 | Must | As a participant, I want biometric material handled locally so that the classroom demonstration exposes as little data as possible. | Demonstrate the hash step in the recognition path with a non-identifying status. Check that no face image, reference template or key was committed. |

## Release evidence

The technical report records the actual Scrum process, implementation, code and Git history. The five-minute video shows the physical setup, live display, recognition and Python output. Link the GitHub repository and shared video from the report. Follow the assignment's English-language submission requirement.

The privacy safeguards in R3 and R4 are project acceptance choices. The assignment requires distinct face-to-number behavior and face hashing.
