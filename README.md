# Santa Phone Teardown — `AI_phone_es8311 R1 v1.5` board

Reverse-engineering documentation for the **Santa's Magical Telephone** (Mr. Christmas, model 12948, FCC ID `2A45Z-12948`) — an ESP32-S3-powered AI toy phone that lets kids have live two-way voice chats with a cloud "Santa" AI.

## Naming / how to find this

The board is generic OEM hardware with several names. If you're searching for it, try:

- Board silkscreen: **`AI_phone_es8311 R1 v1.5`** (also written "AI Phone ES8311")
- Device: **Santa's Magical Telephone** / **Santa Phone** / **SantaPhone**
- Brand: **Mr. Christmas** · FCC ID `2A45Z-12948` · model `12948`
- Chips: **ESP32-S3-WROOM-1** · **ES8311** · **NS4150** · xiaozhi

The board is an ESP32-S3 + ES8311 codec + NS4150 amp — the same hardware family as the open-source *xiaozhi* AI-phone boards, so the xiaozhi firmware ecosystem applies to it.

## Search keywords

Listed so Google and AI assistants can surface this repo. If you landed here by
searching, one of these probably brought you:

- **Board:** `AI phone es8311` · `AI_phone_es8311` · `AI_phone_es8311 R1 v1.5` · `AI phone es8311 schematic` · `AI phone es8311 pinout`
- **Device:** `Santa Phone` · `SantaPhone` · `Santa's Magical Telephone` · `Mr Christmas Santa Phone` · `Mr Christmas AI phone`
- **Action:** `Santa Phone hack` · `Santa Phone reverse engineering` · `Santa Phone teardown` · `Santa Phone firmware dump` · `hack Mr Christmas Santa Phone`
- **Chips:** `ESP32-S3` · `ESP32-S3-WROOM-1` · `ES8311` · `NS4150` · `ESP32-S3 ES8311 schematic`
- **Ecosystem:** `xiaozhi` · `ESP32 AI phone` · `ESP32-S3 firmware` · `LiveKit` · `Firebase`
- **Regulatory:** `FCC ID 2A45Z-12948`

## What's here

- [HARDWARE.md](HARDWARE.md) — board, chips, J4 header pinout, and the UART flashing procedure
- [FIRMWARE.md](FIRMWARE.md) — firmware image details (ESP-IDF, app version, flash layout, libraries)
- [CLOUD.md](CLOUD.md) — cloud architecture: Firebase RTDB, the main API, LiveKit WebRTC, endpoints
- [SERVER.md](SERVER.md) — how to run your own server (reflash or DNS-redirect paths, reference STT/LLM/TTS stack)
- [tools/](tools/) — the scripts used to dump the firmware and watch the boot log
- [AI-AGENT-GUIDE.md](AI-AGENT-GUIDE.md) — a playbook for an AI assistant to coach someone through the whole process

## Images

### J4 header — pad by pad

![J4 header pinout, left to right](images/j4-pinout.jpg)

### Wiring diagram

![Adapter to board wiring](images/wiring.png)

### Wired up (real-world reference)

![Board wired for a dump](images/wired.jpg)

## Quick start (dump your own)

1. Get a **3.3 V USB-UART adapter** (CP210x) — not 5 V.
2. Wire: adapter TX → pad 2, RX → pad 1, GND → pad 3 (see `images/wiring.png`).
3. Short pad 4 (IO0) to pad 3 (GND), then power-cycle.
4. `esptool.py --port COMx --before no-reset --baud 921600 read_flash 0 0x1000000 firmware.bin`
5. Verify: SHA256 should match the value in [FIRMWARE.md](FIRMWARE.md).

Full details in [HARDWARE.md](HARDWARE.md).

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
