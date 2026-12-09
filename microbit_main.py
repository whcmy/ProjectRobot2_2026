"""Flash this program to the BBC micro:bit as main.py."""

from microbit import Image, display, sleep, uart


DIGITS = {
    b"1": Image("00900:09900:00900:00900:09990"),
    b"2": Image("09990:00090:09990:09000:09990"),
    b"3": Image("09990:00090:09990:00090:09990"),
}


def main():
    # Leaving tx and rx unset connects UART to the USB serial interface.
    uart.init(baudrate=115200)
    display.clear()

    while True:
        command = uart.read(1)
        if command == b"?":
            uart.write(b"MBIT READY\n")
        elif command == b"C":
            display.clear()
            uart.write(b"MBIT CLEAR\n")
        elif command in DIGITS:
            display.show(DIGITS[command])
            uart.write(b"MBIT " + command + b"\n")
        else:
            sleep(10)


main()
