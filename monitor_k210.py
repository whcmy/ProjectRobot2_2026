"""Show non-identifying Tiny:bit Pro events from a USB-to-TTL adapter."""

import argparse

import serial


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", required=True, help="COM port of the USB-to-TTL adapter")
    args = parser.parse_args()

    try:
        with serial.Serial(args.port, 115200, timeout=1) as link:
            print("Listening for Tiny:bit Pro events on " + args.port, flush=True)
            while True:
                line = link.readline()
                if line.startswith(b"TINYBIT "):
                    print(line.decode("ascii", errors="replace").strip(), flush=True)
    except KeyboardInterrupt:
        return 0
    except OSError as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
