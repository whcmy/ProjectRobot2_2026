# Hardware Setup and Bench Checks

Use a USB data cable and keep the chassis stationary during a tethered bench session. The USB bench firmware and the K210 vehicle firmware use different UART connections.

## Computer-to-board bench test

1. Open `microbit_main.py` in the [official micro:bit Python Editor](https://python.microbit.org/) and flash it to the board for the USB bench test.
2. Close the editor's serial console before opening the port from Python.
3. On the host, install the dependency and identify the board's port.

```powershell
python -m pip install -r requirements.txt
python microbit_link.py --list
python microbit_link.py --port COM3
python microbit_link.py --port COM3 --show 1
python microbit_link.py --port COM3 --show 2
python microbit_link.py --port COM3 --show 3
python microbit_link.py --port COM3 --clear
```

Replace `COM3` with the real port. On each digit command, verify both the visible LED pattern and the host acknowledgement. After clearing, unplug and reconnect the board and repeat the handshake.

| Check | Expected result | Evidence at repository setup |
| --- | --- | --- |
| Source syntax | Both Python files compile. | Verified. |
| Port discovery | Lists available serial interfaces. | Host CLI exercised. |
| Missing port | Reports a port error with a nonzero status. | Host CLI exercised. |
| Board handshake | The flashed board sends `MBIT READY`. | Physical check pending. |
| LED and clear | The board displays 1, 2 and 3 and then clears. | Physical check pending. |
| Reconnect | The board acknowledges a new command after reconnecting. | Physical check pending. |

## Tiny:bit Pro with the K210 camera

- `tinybit_vision_main.py` runs on the micro:bit. It listens for K210 packets on P2 at 115200 baud, displays digits, clears on unmatched input or lost serial traffic, and sends English diagnostic status on P1.
- For Demo 2, press micro:bit button A three times to show `1`, `2` and `3` in order. Each digit remains visible until the next press. Press B to clear the display and resume camera recognition. The vehicle stays in camera mode after startup until A is pressed.
- `k210_prepare.py` creates the camera's `main.py` from the Yahboom `2.8_face_recog.py` example. The existing `KPU` model folders stay at the root of the K210 TF card. While the camera sees one face, press K1 to register it and check that the count on the camera screen increases. Registration is in memory, so repeat it after a power cycle.
- After three consecutive matches, the K210 hashes the matched face crop and sends the display digit with a flag if SHA-256 succeeds. The camera screen reports `SHA-256 OK` or `HASH ERROR`. The digit remains available if hashing fails. Face images and digests stay off the serial link.
- With the power off, connect the K210 and micro:bit using the car's original harness. The real vehicle build receives K210 TX on micro:bit P2. A USB-to-TTL adapter can read micro:bit P1 with a shared ground for demo output. Run `python monitor_k210.py --port <adapter COM port>`.

### Install the vehicle programs

1. With the car switched off, put the K210 TF card in a computer. Run `python k210_prepare.py "path/to/2.8_face_recog.py" "path/to/card/main.py"` using the [Yahboom facial-recognition example](https://www.yahboom.net/study/Tinybit-Pro/7724). Leave the card's `KPU` model directories in place. Eject the card and put it back in the camera.
2. Load `tinybit_vision_main.py` as `main.py` in the micro:bit Python Editor. Connect the standalone micro:bit over USB and send the program. Disconnect USB and fit the board to the powered-off chassis.
3. Switch on the car. The K210 screen should show its live feed. Check that A displays 1, 2 and 3 and that B returns the display to camera-driven operation. The source glyphs are rotated for viewing from the K210 screen side of the car.
4. With one face in view, press K1 and check the enrolment counter. Repeat for a second participant. Ask the participants to take turns facing the camera. Check the green match box, the corresponding digit and the `SHA-256 OK` status.

The vehicle parser was exercised on a physical micro:bit using test packets from a PC. The assembled vehicle was then verified with the K210 TF card and live participants. See [the verification record](DEMO_VERIFICATION.md) for the evidence from each stage.
