# Santa Phone Teardown — Santa's Magical Telephone

Reverse-engineering documentation for the **Santa's Magical Telephone** (Mr. Christmas, FCC ID `2A45Z-12948`) — an ESP32-S3-powered AI toy phone that lets kids have live two-way voice chats with a cloud "Santa" AI.

## What's here

- [HARDWARE.md](HARDWARE.md) — board, chips, J4 header pinout, and the UART flashing procedure
- [FIRMWARE.md](FIRMWARE.md) — firmware image details (ESP-IDF, app version, flash layout, libraries)
- [CLOUD.md](CLOUD.md) — cloud architecture: Firebase RTDB, the main API, LiveKit WebRTC, endpoints
- [SERVER.md](SERVER.md) — how to run your own server (reflash or DNS-redirect paths, reference STT/LLM/TTS stack)

## Images

- [`images/j4-pinout.jpg`](images/j4-pinout.jpg) — annotated board photo, pad-by-pad
- [`images/wiring.png`](images/wiring.png) — adapter ↔ board wiring diagram

## Device at a glance

| | |
|---|---|
| MCU | ESP32-S3-WROOM-1 (240 MHz, dual-core, rev v0.2) |
| PSRAM | 8 MB octal |
| Flash | 16 MB quad (3.3 V) |
| Audio codec | ES8311 |
| Speaker amp | NS4150 (3 W class-D) |
| WiFi | 2.4 GHz |
| MAC (observed) | `30:ed:a0:b2:9e:bc` |
| Firmware | app 2.0.2 · ESP-IDF v5.4.1 |

## Key discovery: the J4 programming header

The board has a **5-pad header (`J4`) with no silkscreen labels**. Its pinout (left-to-right) was determined empirically:

**1 = TXD0 · 2 = RXD0 · 3 = GND · 4 = IO0 · 5 = unused**

Shorting **pad 4 (IO0) to pad 3 (GND)** puts the ESP32-S3 into download mode on every power-cycle, allowing a full 16 MB firmware dump over UART — no soldering beyond a 2-pad bridge and a 3.3 V USB-UART adapter.

## Disclaimer

For education and personal interoperability. The cloud credentials documented in [CLOUD.md](CLOUD.md) are vendor-embedded in every shipped device; treat them responsibly and prefer responsible disclosure to the vendor.
