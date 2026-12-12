#!/usr/bin/env python3
"""Dump the Santa Phone (ESP32-S3) flash over UART and verify its SHA256.

Prereqs:
  pip install esptool
  Board in download mode (solder jumper pad 4 -> pad 3, then power-cycle).
  3.3 V USB-UART wired to the J4 header (see HARDWARE.md).
"""
import argparse, hashlib, subprocess, sys

EXPECTED_SHA256 = "90be36b7bbdcc88c029baafed7b3a5e7e7581161f14d29cd41da1eed80b70d05"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", "-p", required=True,
                    help="serial port, e.g. COM5 or /dev/ttyUSB0")
    ap.add_argument("--baud", "-b", default=921600, type=int)
    ap.add_argument("--out", "-o", default="santaphone_firmware.bin")
    ap.add_argument("--size", default="0x1000000",
                    help="flash size to read (default 16 MB)")
    args = ap.parse_args()

    cmd = ["esptool.py", "--port", args.port, "--before", "no-reset",
           "--baud", str(args.baud), "read_flash", "0", args.size, args.out]
    print("Running:", " ".join(cmd))
    r = subprocess.run(cmd)
    if r.returncode != 0:
        print("esptool failed with code", r.returncode, file=sys.stderr)
        sys.exit(r.returncode)

    h = hashlib.sha256(open(args.out, "rb").read()).hexdigest()
    print("\nSHA256:", h)
    if h == EXPECTED_SHA256:
        print("MATCHES the reference dump.")
    else:
        print("NOTE: differs from the reference dump "
              "(different app version or flash layout).")


if __name__ == "__main__":
    main()
