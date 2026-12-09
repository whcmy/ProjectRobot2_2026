"""Prepare the Tiny:bit Pro camera script from Yahboom's 2.8 example."""

import argparse
from pathlib import Path


HASH_REPORTER = '''
try:
    from uhashlib import sha256
except ImportError:
    try:
        from hashlib import sha256
    except ImportError:
        sha256 = None


def face_bytes(crop):
    """Encode a fixed-size grayscale sample of the actual face crop."""
    sample = crop.resize(32, 32)
    pixels = bytearray(1024)
    for y in range(32):
        for x in range(32):
            pixel = sample.get_pixel(x, y)
            if isinstance(pixel, (tuple, list)):
                r, g, b = pixel
                pixel = (77 * r + 150 * g + 29 * b) >> 8
            pixels[y * 32 + x] = pixel & 255
    return pixels


class FaceHashReporter:
    def __init__(self):
        self.reset()

    def reset(self):
        self.slot = None
        self.frames = 0
        self.result = "N"
        self.status = "WAITING FOR MATCH"

    def observe(self, slot, crop):
        if slot != self.slot:
            self.reset()
            self.slot = slot
        self.frames += 1
        if self.frames == 3:
            self.result = "Y%02d" % slot
            try:
                if sha256 is None:
                    raise RuntimeError("SHA-256 unavailable")
                digest = sha256(bytes(face_bytes(crop))).digest()
                if len(digest) != 32:
                    raise RuntimeError("Invalid SHA-256 output")
                self.result = "Y%02dH" % slot
                self.status = "TX %d | SHA-256 OK" % (slot + 1)
                print("FACE MATCHED | DIGIT %d | SHA-256 GENERATED" % (slot + 1))
            except Exception as error:
                self.status = "TX %d | HASH ERROR" % (slot + 1)
                print("FACE HASH ERROR:", error)
        return self.result


reporter = FaceHashReporter()
'''


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError("Unexpected Yahboom script near: " + old.splitlines()[0])
    return source.replace(old, new, 1)


def build(source):
    source = replace_once(source, "serial = ybserial()\n", "serial = ybserial()\n" + HASH_REPORTER)
    source = replace_once(
        source,
        "BOUNCE_PROTECTION = 50\n",
        "BOUNCE_PROTECTION = 50\nregistration_requested_at = 0\n",
    )
    source = replace_once(
        source,
        "    global start_processing\n    start_processing = True\n",
        "    global start_processing, registration_requested_at\n"
        "    registration_requested_at = time.ticks_ms()\n    start_processing = True\n",
    )
    source = replace_once(
        source,
        "    dect = kpu.regionlayer_yolo2()\n",
        "    dect = kpu.regionlayer_yolo2()\n"
        "    if start_processing and time.ticks_diff(time.ticks_ms(), registration_requested_at) > 2000:\n"
        "        start_processing = False\n",
    )
    source = replace_once(
        source,
        "    if len(dect) > 0:\n        for l in dect :",
        "    if len(dect) == 1:\n        for l in dect :",
    )
    source = replace_once(
        source,
        '                record_ftrs.append(feature)\n                print("record_ftrs:%d" % len(record_ftrs))',
        '                if len(record_ftrs) < 3:\n'
        '                    record_ftrs.append(feature)\n'
        '                    print("ENROLLED DIGIT %d" % len(record_ftrs))',
    )
    source = replace_once(
        source,
        '                if index < 10:\n                    index="%02d"%index\n                msg_ = "%s%s"%("Y",str(index))',
        '                msg_ = reporter.observe(index, face_cut)',
    )
    source = replace_once(
        source,
        '                msg_ = "N"\n            del (face_cut_128)',
        '                reporter.reset()\n                msg_ = "N"\n            del (face_cut_128)',
    )
    source = replace_once(
        source,
        '    if len(dect) > 0:\n       send_data',
        '    if len(dect) == 1:\n       send_data',
    )
    source = replace_once(
        source,
        '    else :\n        serial.send("#")',
        '    else:\n        reporter.reset()\n'
        '        serial.send("$08M,#" if len(dect) > 1 else "$08Z,#")',
    )
    return replace_once(
        source,
        '    img.draw_string(0, 215, "press boot key to regist face", color=(255, 100, 0), scale=2.0)',
        '    img.draw_string(0, 177, reporter.status, color=(255, 255, 0), scale=1)\n'
        '    img.draw_string(0, 215, "K1: ENROL | %d/3" % len(record_ftrs), color=(255, 100, 0), scale=2)',
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("upstream", type=Path, help="Original 2.8_face_recog.py")
    parser.add_argument("output", type=Path, help="Path at which to create the new main.py")
    args = parser.parse_args()
    if args.upstream.resolve() == args.output.resolve():
        parser.error("The output must be a separate file.")
    source = build(args.upstream.read_text(encoding="utf-8-sig"))
    compile(source, str(args.output), "exec")
    args.output.write_text(source, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
