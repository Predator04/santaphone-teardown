# Hardware

## Board

- Silkscreen: **`AI_phone_es8311`** · **`R1 v1.5`**
- Main board: ESP32-S3-WROOM-1 module + ES8311 codec + NS4150 amp + speaker connector
- Separate handset board: microphone + LED (4-wire cable)
- Power: **DC 5 V 1 A** external adapter — **no on-board USB connector**
- The toy's "black button" is a call/control button, **not** the boot (IO0) button

## Key components

| Component | Part | Notes |
|---|---|---|
| MCU | ESP32-S3-WROOM-1 | ESP32-S3, rev v0.2, 240 MHz, Wi-Fi + BT 5 (LE) |
| PSRAM | 8 MB octal (AP_3v3) | inside the WROOM-1 module |
| Flash | 16 MB quad, 3.3 V | inside the WROOM-1 module |
| Audio codec | ES8311 (Everest Semiconductor) | I2S + I2C, mono |
| Amp | NS4150 | 3 W class-D |
| Crystal | 40 MHz | |

## J4 programming header

A row of 5 gold/solder pads near the ESP32 module. Only the `J4` name is silkscreened; the individual pads are unlabeled. Pinout (left → right):

| Pad | Function | GPIO |
|-----|----------|------|
| 1 | **TXD0** (UART0 TX) | GPIO43 |
| 2 | **RXD0** (UART0 RX) | GPIO44 |
| 3 | **GND** | — |
| 4 | **IO0** (boot strap) | GPIO0 |
| 5 | (unused) | — |

> **Finding:** pad 4 is the true GPIO0: shorting it to GND yields `boot:0x3 (DOWNLOAD(USB/UART0))`. (During probing, driving pad 2's line high also perturbed the ROM `boot:` value — that's the UART downloader reacting to the RX line, not a strapping pin: on the ESP32-S3 the strapping pins are GPIO0/3/45/46.)

![J4 header pad-by-pad](images/j4-pinout.jpg)

![Adapter to board wiring](images/wiring.png)

## Flashing / dumping the firmware

**Wiring — 3.3 V USB-UART (CP210x recommended; do NOT use a 5 V adapter):**

- adapter **TX → pad 2** (RXD0)
- adapter **RX → pad 1** (TXD0)
- adapter **GND → pad 3** (GND)

**Wire colors** (as wired on the reference board): pad 1 = **blue** (TXD0), pad 2 = **purple** (RXD0), pad 3 = **gray** (GND) — these three run to the adapter. Pad 4 (**IO0**) is **solder-jumpered to pad 3 (GND)** to enter download mode; pad 5 is unused. The images use these same colors.

**Enter download mode:**

1. Solder/short **pad 4 (IO0) to pad 3 (GND)** — or hold IO0 low.
2. Power-cycle the board (5 V in/out).
3. ROM banner reads `boot:0x3 (DOWNLOAD(USB/UART0))` + `waiting for download`.

**esptool:**

```bash
esptool.py --port COMx --before no-reset flash_id
esptool.py --port COMx --before no-reset --baud 921600 read_flash 0 0x1000000 firmware.bin
```

The full 16 MB dump takes ~3.5 min at 921600 baud (210 s observed).

> **Watch out:** a serial *monitor* holding the same COM port steals esptool's sync responses. Close any monitor before running esptool.

## Audio codec pinout (for custom firmware)

The audio path is **ES8311** (codec) + **NS4150** (amp). The ES8311 I2C address is **`0x18`**.

The exact GPIO wiring for *this* board is not in the public xiaozhi repo (it's a custom board) — it must be extracted from the firmware dump (the `santa_magical_telephone_bsp` component holds the pin assignments) or probed with a multimeter. The pins to determine:

| Signal | Direction | Notes |
|---|---|---|
| ES8311 I2C SDA / SCL | ESP32 → codec | 2 pins (control) |
| ES8311 I2S MCLK / BCLK / LRCK | ESP32 → codec | 3 pins (clock) |
| ES8311 DSDIN (playback) | ESP32 → codec | 1 pin |
| ES8311 ASDOUT (capture) | codec → ESP32 | 1 pin |
| NS4150 CTRL (amp enable) | ESP32 → amp | 1 pin |
| Call button | → ESP32 | 1 pin |

Reference firmware: [iotsystem/xiaozhi-esp32](https://github.com/iotsystem/xiaozhi-esp32) — see its custom-board guide for how to add a new board definition once the pins are known.

## Boot log

Normal boot:

```
ESP-ROM:esp32s3-20210327
Build:Mar 27 2021
rst:0x1 (POWERON),boot:0xb (SPI_FAST_FLASH_BOOT)
...
I (991) app_init: App version:      2.0.2
I (1007) app_init: ESP-IDF:          v5.4.1-675-g41ac26292f-dirty
I (1024) efuse_init: Chip rev:         v0.2
```

Download mode shows `boot:0x3 (DOWNLOAD(USB/UART0))` followed by `waiting for download`.
