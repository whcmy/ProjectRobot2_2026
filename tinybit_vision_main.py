"""Show manual digits or K210 face slots on the Tiny:bit Pro micro:bit."""


TIMEOUT_MS = 900


class VisionPackets:
    """Keep unfinished UART packets across reads and resynchronise at '$'."""

    def __init__(self):
        self._packet = bytearray()

    def feed(self, chunk):
        for byte in chunk:
            if byte == 36:  # $
                self._packet = bytearray(b"$")
            elif byte == 35:  # #
                packet = bytes(self._packet)
                self._packet = bytearray()
                if not packet:
                    yield 0, "NO FACE"
                elif packet in (b"$08N,", b"$08Z,", b"$08M,", b"$08E,"):
                    yield 0, {
                        b"$08N,": "NO MATCH",
                        b"$08Z,": "NO FACE",
                        b"$08M,": "MULTIPLE FACES",
                        b"$08E,": "HASH ERROR",
                    }[packet]
                elif packet[:5] == b"$08Y0" and packet[5:6] in (b"0", b"1", b"2"):
                    if packet[6:] == b"H,":
                        yield packet[5] - 47, "HASH OK"
                    elif packet[6:] == b",":
                        yield packet[5] - 47, "HASH PENDING"
            elif self._packet:
                if len(self._packet) < 18:
                    self._packet.append(byte)
                else:
                    self._packet = bytearray()


def select_display(manual_digit, advance, resume, vision_result):
    if resume:
        return 0, (0, "VISION MODE")
    if advance:
        manual_digit = manual_digit % 3 + 1
        return manual_digit, (manual_digit, "DEMO 2")
    if manual_digit:
        return manual_digit, None
    return 0, vision_result


def run(use_usb=False):
    from microbit import Image, button_a, button_b, display, pin1, pin2
    from microbit import running_time, sleep, uart

    # Patterns are rotated 180 degrees for viewing from the camera screen side.
    digits = (
        Image("09990:00900:00900:00990:00900"),
        Image("09990:00090:09990:09000:09990"),
        Image("09990:09000:09990:09000:09990"),
    )
    if use_usb:
        uart.init(baudrate=115200)
    else:
        uart.init(baudrate=115200, tx=pin1, rx=pin2)
    decoder = VisionPackets()
    display.clear()
    last_packet = running_time()
    previous = None
    manual_digit = 0

    while True:
        data = uart.read()
        result = None
        if data:
            if use_usb and data == b"?":
                uart.write(b"TINYBIT READY\n")
            else:
                for result in decoder.feed(data):
                    last_packet = running_time()

        if result is None and running_time() - last_packet >= TIMEOUT_MS:
            result = 0, "LINK IDLE"

        manual_digit, result = select_display(
            manual_digit, button_a.was_pressed(), button_b.was_pressed(), result
        )

        if result is not None and result != previous:
            digit, status = result
            if digit:
                display.show(digits[digit - 1])
                uart.write("TINYBIT DIGIT {} | {}\n".format(digit, status))
            else:
                display.clear()
                uart.write("TINYBIT CLEAR | {}\n".format(status))
            previous = result
        sleep(10)


if __name__ == "__main__":
    run()
