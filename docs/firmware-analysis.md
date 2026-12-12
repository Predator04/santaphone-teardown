# Firmware Analysis (Claude Code, 2026-12-12)

Deep analysis of the 16 MB flash dump. Offsets are into the raw image; ESP32-S3 Xtensa, 16 MB SPI flash, dual-OTA.

## Image layout & partition table

Standard partition table at `0x8000` (magic `0xAA50`):

| offset | size | type | label |
|--------|------|------|-------|
| `0x009000` | 16 KB | nvs | `nvs` |
| `0x00d000` | 8 KB | otadata | `otadata` |
| `0x00f000` | 4 KB | phy | `phy_init` |
| `0x010000` | 4500 KB | app (factory) | `factory` |
| `0x480000` | 4500 KB | app (ota_0) | `ota_0` |
| `0x8f0000` | 4500 KB | app (ota_1) | `ota_1` |
| `0xd55000` | 2600 KB | data | `storage` |

Bootloader at `0x0000` (~14 KB) — **no Secure Boot V2 verification compiled in**.

App slots (from each `esp_app_desc_t`):

| slot | version | project | ESP-IDF | built |
|------|---------|---------|---------|-------|
| factory | 0.2.7 | `src` | v5.3.1 | Jun 17 2025 |
| ota_0 | 1.0.4 | `main` | v5.4-dirty | Dec 3 2025 |
| ota_1 (active) | 2.0.2 | `main` | v5.4.1-675-g41ac26292f-dirty | Nov 27 2026 |

Active slot = `ota_1` (otadata `seq=2` → `(2-1) % 2 = 1`).

## OTA mechanism — RSA-3072 signature (public key only)

- Download URL (hardcoded): `https://firmware.santasmagicaltelephone.com/src_encryption.bin`
- Transport: plain HTTPS (`esp_https_ota`), certs from `esp-x509-crt-bundle` (no pinning).
- `src_encryption.bin` is **not** decrypted — the name is misleading. No `esp_encrypted_img` component is linked, no decrypt callback registered.
- It's a standard ESP-IDF app image + a 4 KB Secure Boot V2 RSA-3072-PSS signature block.
- All three slots are signed by the **same** RSA key (public key digest `278ad10d…5972f5eb`; exponent 65537).
- `CONFIG_SECURE_SIGNED_ON_UPDATE_NO_SECURE_BOOT=y` — the signature is verified only on the OTA-update path, not on boot.

**Conclusion:** forging an OTA the stock firmware accepts requires the RSA-3072 *private* key, which is not on the device → **impossible**. But the bootloader has no Secure Boot, so an unsigned app can be flashed directly over UART to `factory`/`ota_0`/`ota_1`. For OTA on *replacement* firmware, disable `CONFIG_SECURE_SIGNED_ON_UPDATE_NO_SECURE_BOOT` (or use your own key).

## GPIO pin map — not yet recovered

- BSP source: `./components/santa_magical_telephone_bsp/santa_magical_telephone.c`
- Log tags present: `bsp_i2c_init`, `santa_led_configure_gpio`, `santa_buttons_init`, `santa_media_init`, `santa_ringtone`, `build_capturer_system`, `build_renderer_system`, `SANTA_BOARD`, `SANTA_BUTTONS`, `SANTA_CAPTURE`, `SANTA_RINGTONE`.
- Pin numbers are immediates in the Xtensa code (not in `.rodata`), so they need a Xtensa disassembler (`xtensa-esp32s3-elf-objdump` or capstone with Xtensa). Not yet extracted.

## Secrets found (REDACTED)

- Firebase RTDB auth token: 40-char, file `0x90d64c` (used as `?auth=` for the `/nonCallLogs` + `/devices` writes).
- API/device token: 32-char, file `0x8f75c5`.
- NVS (`0x9000..0xd000`) holds `sta.ssid` + `sta.pswd` (WiFi credentials) in **plaintext** (NVS encryption not enabled), plus device serial as `key1`.
- UUID constant `258EAFA5-E914-47DA-95CA-C5AB0DC85B11` at `0x919910` (likely a service UUID, not a secret).

## Flash encryption

Not enabled — DROM text is plainly readable in the raw dump.

## LiveKit

LiveKit carries the real-time call audio (SRTP/DTLS, WebSocket signalling). The join URL + room token are fetched per-call from the HTTPS API; nothing is baked in.
