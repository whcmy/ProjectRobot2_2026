"""Connect to a BBC micro:bit running microbit_main.py over USB serial."""

import argparse
from time import monotonic

import serial
from serial.tools import list_ports


class MicrobitDisplay:
    """Send digits to the board and wait for the board to confirm each command."""

    def __init__(self, port: str):
        self._serial = serial.Serial(port, 115200, timeout=0.25, write_timeout=1)
        try:
            self._serial.reset_input_buffer()
            deadline = monotonic() + 3
            while monotonic() < deadline:
                try:
                    self._exchange(b"?", b"MBIT READY\n", timeout=0.5)
                    return
                except TimeoutError:
                    continue
            raise TimeoutError(
                f"No micro:bit response on {port}. Check the port and flash microbit_main.py."
            )
        except (OSError, KeyboardInterrupt):
            self._serial.close()
            raise

    def _exchange(self, command: bytes, expected: bytes, timeout: float = 1) -> None:
        self._serial.write(command)
        deadline = monotonic() + timeout
        line = bytearray()
        while monotonic() < deadline:
            line.extend(self._serial.read_until(size=32))
            if line.endswith(b"\n"):
                if line == expected:
                    return
                line.clear()
            elif len(line) >= 32:
                line.clear()
        raise TimeoutError(f"No confirmation from {self._serial.port}.")

    def show_digit(self, digit: int) -> None:
        if type(digit) is not int or digit not in (1, 2, 3):
            raise ValueError("The micro:bit display accepts 1, 2, or 3.")
        command = str(digit).encode("ascii")
        self._exchange(command, b"MBIT " + command + b"\n")

    def clear(self) -> None:
        self._exchange(b"C", b"MBIT CLEAR\n")

    def close(self) -> None:
        self._serial.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--list", action="store_true", help="List serial ports and exit")
    action.add_argument("--clear", action="store_true", help="Clear the LED matrix")
    action.add_argument("--show", type=int, choices=(1, 2, 3), help="Display a digit")
    parser.add_argument("--port", help="Serial port, such as COM3 on Windows")
    args = parser.parse_args()

    if args.list:
        ports = sorted(list_ports.comports())
        for port in ports:
            print(f"{port.device}: {port.description}")
        if not ports:
            print("No serial ports found.")
        return 0
    if not args.port:
        parser.error("--port is required unless you use --list")

    try:
        with MicrobitDisplay(args.port) as board:
            print(f"Connected to micro:bit on {args.port}.")
            if args.show is not None:
                board.show_digit(args.show)
                print(f"Display confirmed: {args.show}")
            elif args.clear:
                board.clear()
                print("Display cleared.")
    except OSError as error:
        parser.exit(1, f"{error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
