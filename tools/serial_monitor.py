#!/usr/bin/env python3
"""Capture the ESP32-S3 ROM boot banner over UART.

Power-cycle the board while this runs to see the chip, boot mode, app version
and ESP-IDF version. Normal boot prints `boot:0xb`; download mode prints
`boot:0x3 (DOWNLOAD(USB/UART0))`.

Prereqs: pip install pyserial
"""
import argparse, re, sys, time

import serial


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", "-p", required=True,
                    help="serial port, e.g. COM5 or /dev/ttyUSB0")
    ap.add_argument("--baud", "-b", default=115200, type=int)
    ap.add_argument("--seconds", "-t", default=30, type=int)
    ap.add_argument("--out", "-o", default="boot-log.txt")
    args = ap.parse_args()

    ser = serial.Serial(args.port, args.baud, timeout=0.5)
    log = open(args.out, "wb")
    end = time.time() + args.seconds
    print(f"Monitoring {args.port} for {args.seconds}s -> {args.out}. "
          "Power-cycle the board now.")
    while time.time() < end:
        n = ser.in_waiting
        if n:
            data = ser.read(n)
            log.write(data)
            log.flush()
            txt = data.decode("utf-8", "replace")
            txt = re.sub(r"\x1b\[[0-9;]*m", "", txt)  # strip ANSI color
            sys.stdout.write(txt)
            sys.stdout.flush()
        time.sleep(0.1)
    log.close()
    ser.close()
    print("\nDone.")


if __name__ == "__main__":
    main()
