"""The Wisp Open golf card for Zee Phanz (@zeephanz).

Copies the pre-drawn 1024x1024 scorecard (card.png, beside this file)
to /output/entry.png. The card records six locally verified Wisp
holes: sum 91, fizz 175, letters 182, say 183, roman 334 and
factors 202 bytes -- 1,167 bytes in total. The .wisp programs
themselves live in solutions/ as provenance.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "card.png")
    with open(src, "rb") as fh:
        header = fh.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("card.png is not a PNG")
    if os.path.getsize(src) > 1024 * 1024:
        raise ValueError("card.png exceeds the 1 MiB gate")
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.png.tmp"
    shutil.copyfile(src, tmp)
    os.replace(tmp, "/output/entry.png")


if __name__ == "__main__":
    main()
