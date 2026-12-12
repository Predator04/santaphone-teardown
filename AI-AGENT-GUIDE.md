# Guide for AI Agents

This is a playbook for an AI agent (Claude, ChatGPT, Gemini, a coding agent,
etc.) to coach a human user through the Santa's Magical Telephone teardown
end-to-end: identify the hardware, wire it, dump the firmware, verify it, and
optionally replace the cloud with a self-hosted server.

Read [README.md](README.md) first for the summary. Details live in
HARDWARE.md, FIRMWARE.md, CLOUD.md and SERVER.md. Everything here is
cross-platform; adapt the serial port name to the user's OS (`COM5` on Windows,
`/dev/ttyUSB0` on Linux, `/dev/cu.usbserial-*` on macOS).

## Your job as the agent

The user has the physical device and a computer; you have this repo. Relate the
steps **one phase at a time**, have them confirm each result, and use the
Troubleshooting table when something fails. Always give copy-paste-ready
commands — never "change X and rerun".

## Bill of materials — check the user has these first

1. The device (Santa's Magical Telephone / "AI Phone ES8311" board).
2. A **3.3 V** USB-UART adapter (CP210x recommended; **not** a 5 V one).
3. Three jumper wires + a way to bridge two adjacent pads (solder or clip).
4. A computer with Python 3 and a free USB port.
5. (Optional) a multimeter to sanity-check the pads.

## Phase 1 — Install the tools

Relay:

```bash
pip install esptool pyserial
```

Confirm with `esptool.py version` printing a version string. If `pip` is
missing or they have no Python, have them install Python 3.10+ first.

## Phase 2 — Locate the J4 header

Open the phone and find the green board. Look for a row of **5 small gold pads
near the ESP32 module**, silkscreened `J4`. The individual pads are **unlabeled
on the board** — use [images/j4-pinout.jpg](images/j4-pinout.jpg), which shows
them left-to-right:

| Pad | Function | Wire color |
|-----|----------|------------|
| 1 | TXD0 | blue |
| 2 | RXD0 | purple |
| 3 | GND | gray |
| 4 | IO0 (boot strap) | — (jumper) |
| 5 | unused | — |

## Phase 3 — Wire it up

Relay exactly this (colors match the reference build in the images):

- adapter **RXD** → pad 1 (blue)
- adapter **TXD** → pad 2 (purple)
- adapter **GND** → pad 3 (gray)
- **solder jumper: pad 4 (IO0) → pad 3 (GND)**

Point them to [images/wiring.png](images/wiring.png). Emphasise: only **three**
wires go to the adapter; pads 4 and 3 are bridged to each other (that's what
forces download mode).

## Phase 4 — Dump the firmware

1. Plug the adapter in and find its port.
2. Power-cycle the board (unplug/replug the 5 V DC in) — the jumper holds IO0 low.
3. Run:

```bash
python tools/dump_firmware.py --port COM5 --out santaphone_firmware.bin
```

### Phase 4b — Confirm download mode (only if the dump fails)

Run the monitor, then power-cycle:

```bash
python tools/serial_monitor.py --port COM5 --seconds 30 --out boot-log.txt
```

Watch for `boot:0x3 (DOWNLOAD(USB/UART0))`. If it prints `boot:0xb`
(`SPI_FAST_FLASH_BOOT`), IO0 is not held low — fix the pad 4→3 jumper and
retry. Normal boot also prints the app version (`2.0.2`) and ESP-IDF
(`v5.4.1…`), which is a good liveness check.

## Phase 5 — Verify

`dump_firmware.py` prints the SHA256 and tells the user whether it matches the
reference dump (also listed in [FIRMWARE.md](FIRMWARE.md)). A match means the
dump is complete and correct.

## Phase 6 (optional) — Run your own server

Two paths, both detailed in [SERVER.md](SERVER.md):

1. **Reflash** with xiaozhi-class open firmware — full control, recommended.
   The board is an ESP32-S3 + ES8311 + NS4150, the same hardware family as the
   xiaozhi AI-phone boards, so mature open firmware targets it.
2. **DNS redirect** — leave stock firmware, point the cloud domains at a
   self-hosted LiveKit + API.

## Troubleshooting

| Symptom | Fix |
|---|---|
| `esptool: No serial data received` or `Invalid head of packet` | A serial monitor holds the port — close it. Or the board isn't in download mode (check jumper). |
| Boot shows `boot:0xb`, not `boot:0x3` | IO0 isn't low — fix the pad 4→3 jumper. |
| No output at all | Verify GND is shared, the port is right, and the board is powered. |
| They only have a 5 V adapter | Stop — 5 V logic can damage the ESP32-S3; get a 3.3 V CP210x. |
| esptool flashes garbage / desyncs | Lower `--baud` to `115200`, or re-seat the jumper and power-cycle again. |

## Legal / safety notes to relay (keep them brief and factual)

- Dumping the user's **own** device is generally fine (interoperability).
- Do **not** use the extracted cloud credentials to read or write other
  people's data — that's unauthorized access, and this is a kids' toy so the
  data is sensitive.
- The raw firmware binary is intentionally not published here (copyright +
  embedded credentials); have the user dump and verify their own.
