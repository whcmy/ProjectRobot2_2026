# Hardware Setup and Bench Checks

The current source implements the physical USB display link. The camera-based recognition and face hash are still open. Use a USB data cable and keep the chassis stationary during a tethered bench session.

1. Open `microbit_main.py` in the [official micro:bit Python Editor](https://python.microbit.org/) and flash it to the board.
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
