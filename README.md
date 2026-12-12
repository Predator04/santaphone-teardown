# Santa Phone Teardown — `AI_phone_es8311 R1 v1.5` board

> **Santa Phone teardown** — how to open, dump the firmware, and run your own AI server on the Mr. Christmas **Santa's Magical Telephone** (ESP32-S3 + ES8311 "AI_phone_es8311 R1 v1.5" board, FCC ID `2A45Z-12948`).

## Contents

- [Naming / how to find this](#naming--how-to-find-this)
- [Search keywords](#search-keywords)
- [What's here](#whats-here)
- [Images](#images)
- [Quick start](#quick-start-dump-your-own)
- [Device at a glance](#device-at-a-glance)
- [Key discovery: the J4 header](#key-discovery-the-j4-programming-header)
- [FAQ](#faq)
- [Why would I do this?](#why-would-i-do-this)
- [Is it legal / safe?](#is-it-legal--safe)

## Naming / how to find this

The board is generic OEM hardware with several names. If you're searching for it, try:

- Board silkscreen: **`AI_phone_es8311 R1 v1.5`** (also written "AI Phone ES8311")
- Device: **Santa's Magical Telephone** / **Santa Phone** / **SantaPhone**
- Brand: **Mr. Christmas** · FCC ID `2A45Z-12948` · model `12948`
- Chips: **ESP32-S3-WROOM-1** · **ES8311** · **NS4150** · xiaozhi

The board is an ESP32-S3 + ES8311 codec + NS4150 amp — the same hardware family as the open-source *xiaozhi* AI-phone boards, so the xiaozhi firmware ecosystem applies to it.

## Search keywords

Listed so Google and AI assistants can surface this repo. If you landed here by searching, one of these probably brought you:

- **Board:** `AI phone es8311` · `AI_phone_es8311` · `AI_phone_es8311 R1 v1.5` · `AI phone es8311 schematic` · `AI phone es8311 pinout` · `AI phone ES8311 wiring diagram` · `ES8311 I2C address 0x18`
- **Device:** `Santa Phone` · `SantaPhone` · `Santa's Magical Telephone` · `Mr Christmas Santa Phone` · `Mr Christmas AI phone` · `Mr Christmas 12948`
- **Action:** `Santa Phone hack` · `Santa Phone jailbreak` · `Santa Phone root` · `Santa Phone reverse engineering` · `Santa Phone teardown` · `Santa Phone firmware dump` · `Santa Phone custom firmware` · `Santa Phone self-hosted server` · `Santa Phone replace cloud` · `Santa Phone ChatGPT` · `Santa Phone local LLM` · `hack Mr Christmas Santa Phone`
- **Chips:** `ESP32-S3` · `ESP32-S3-WROOM-1` · `ES8311` · `NS4150` · `ESP32-S3 ES8311 schematic` · `ESP32-S3 download mode UART` · `ESP32-S3 IO0 boot` · `esp32s3-20210327`
- **Ecosystem:** `xiaozhi` · `ESP32 AI phone` · `ESP32-S3 firmware` · `LiveKit` · `Firebase` · `ESP32-S3 boot log octal_psram 8MB`
- **Privacy/support:** `Santa Phone privacy` · `Santa Phone kids data` · `Santa Phone COPPA` · `Santa Phone not connecting` · `Santa Phone troubleshooting`
- **Regulatory:** `FCC ID 2A45Z-12948`

## What's here

- [HARDWARE.md](HARDWARE.md) — board, chips, J4 header pinout, and the UART flashing procedure
- [FIRMWARE.md](FIRMWARE.md) — firmware image details (ESP-IDF, app version, flash layout, libraries, dump SHA256)
- [CLOUD.md](CLOUD.md) — cloud architecture: Firebase RTDB, the main API, LiveKit WebRTC, endpoints
- [SERVER.md](SERVER.md) — how to run your own server (reflash or DNS-redirect paths, reference STT/LLM/TTS stack)
- [tools/](tools/) — the scripts used to dump the firmware and watch the boot log
- [AI-AGENT-GUIDE.md](AI-AGENT-GUIDE.md) — a playbook for an AI assistant to coach someone through the whole process
- [CHANGELOG.md](CHANGELOG.md) — dated research log

## Images

### J4 header — pad by pad

![AI_phone_es8311 R1 v1.5 J4 header pinout — TXD0, RXD0, GND, IO0, unused, left to right](images/j4-pinout.jpg)

### Wiring diagram

![Santa Phone J4 header to USB-UART wiring diagram — RX to pad 1, TX to pad 2, GND to pad 3, solder jumper pad 4 to pad 3](images/wiring.png)

### Wired up (real-world reference)

![Santa's Magical Telephone board wired to a CP210x USB-UART adapter for firmware dump](images/wired.jpg)

## Quick start (dump your own)

1. Get a **3.3 V USB-UART adapter** (CP210x) — not 5 V.
2. Wire: adapter TX → pad 2, RX → pad 1, GND → pad 3 (colors in the diagram: blue/purple/gray).
3. Solder a jumper pad 4 (IO0) to pad 3 (GND), then power-cycle.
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
| Wireless | Wi-Fi (2.4 GHz) + Bluetooth 5 (LE) |
| MAC (observed) | `30:ed:a0:b2:9e:bc` |
| Firmware | app 2.0.2 · ESP-IDF v5.4.1 |

## Key discovery: the J4 programming header

The board has a **5-pad header (`J4`) with no silkscreen labels**. Its pinout (left-to-right) was determined empirically:

**1 = TXD0 · 2 = RXD0 · 3 = GND · 4 = IO0 · 5 = unused**

Shorting **pad 4 (IO0) to pad 3 (GND)** puts the ESP32-S3 into download mode on every power-cycle, allowing a full 16 MB firmware dump over UART — no soldering beyond a 2-pad bridge and a 3.3 V USB-UART adapter.

```text
ESP-ROM:esp32s3-20210327
rst:0x1 (POWERON),boot:0xb (SPI_FAST_FLASH_BOOT)
I (685) esp_psram: Found 8MB PSRAM device
I (991) app_init: App version:      2.0.2
I (1007) app_init: ESP-IDF:          v5.4.1-675-g41ac26292f-dirty
```

## FAQ

**What is the Santa's Magical Telephone?**
A kids' AI toy phone by Mr. Christmas that lets children have live two-way voice chats with a cloud "Santa" AI (WebRTC audio via LiveKit).

**What chip is inside the Santa Phone?**
An ESP32-S3-WROOM-1 module with an ES8311 audio codec and NS4150 amplifier, 16 MB flash and 8 MB PSRAM.

**Can I use my own AI (ChatGPT / a local LLM) with the Santa Phone?**
Yes — reflash it with xiaozhi-class open firmware and point it at your own server, or use DNS redirection. See [SERVER.md](SERVER.md).

**Does the Santa Phone work offline?**
Not out of the box — it requires the vendor cloud. Self-hosting removes that dependency.

**Where does the Santa Phone send kids' voice recordings?**
To the vendor's cloud (LiveKit + Firebase RTDB). Details in [CLOUD.md](CLOUD.md).

**Is the Santa Phone firmware open source?**
No, but it's ESP-IDF based, and this repo documents how to replace it.

**How do I dump the Santa Phone firmware?**
Wire the J4 header to a 3.3 V USB-UART adapter, short IO0 to GND, and run esptool. See the [quick start](#quick-start-dump-your-own) and [HARDWARE.md](HARDWARE.md).

**What is the J4 header on the AI_phone_es8311 board?**
An unlabeled 5-pad programming header (TXD0, RXD0, GND, IO0, unused) documented in [HARDWARE.md](HARDWARE.md).

**Who makes the Santa Phone?**
Mr. Christmas (retail model 12948, FCC ID `2A45Z-12948`).

**What is FCC ID 2A45Z-12948?**
The FCC grantee identifier for the Santa's Magical Telephone.

## Why would I do this?

- Run Santa on **ChatGPT, Claude, or a local LLM** instead of the vendor's cloud
- Give Santa a **custom voice** (e.g. ElevenLabs)
- Keep the toy working **after the vendor shuts down its servers**
- **Privacy** — keep kids' voice data on your own server
- **Learn** ESP32-S3 reverse engineering on a cheap, accessible target

## Is it legal / safe?

Dumping and modifying your **own** device is generally fine (personal interoperability). What's not fine: using the vendor-embedded cloud credentials in [CLOUD.md](CLOUD.md) to read or write **other people's** data — that's unauthorized access, and because this is a kids' toy the data is sensitive. This repo publishes the architecture but **not** the credential values, and it does not publish the firmware binary (copyright + embedded credentials). If you find a security issue, consider responsible disclosure to the vendor.

## License

MIT — see [LICENSE](LICENSE).
