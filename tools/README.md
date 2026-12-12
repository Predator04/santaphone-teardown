# Tools

Python scripts used to dump the firmware and watch the boot log. Requirements:

```bash
pip install esptool pyserial
```

## dump_firmware.py

Reads the full 16 MB flash over UART and verifies the SHA256 against the
reference dump (from [FIRMWARE.md](../FIRMWARE.md)).

```bash
python dump_firmware.py --port COM5 --out santaphone_firmware.bin
```

Prereqs: board in download mode (solder jumper pad 4 → pad 3, then
power-cycle), 3.3 V USB-UART on the J4 header (see [HARDWARE.md](../HARDWARE.md)).

## serial_monitor.py

Captures the ROM boot banner — confirms the chip, boot mode, app version and
ESP-IDF version.

```bash
python serial_monitor.py --port COM5 --seconds 30 --out boot-log.txt
```

Power-cycle the board while it runs. Normal boot prints `boot:0xb`
(`SPI_FAST_FLASH_BOOT`); download mode prints `boot:0x3
(DOWNLOAD(USB/UART0))` + `waiting for download`.

> **Watch out:** a serial *monitor* holding the same port steals esptool's sync
> responses — close any monitor before running `dump_firmware.py`.
