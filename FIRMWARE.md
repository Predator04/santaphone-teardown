# Firmware

## Image

- Flash size: **16 MB** (`0x1000000`)
- App version: **2.0.2**
- ESP-IDF: `v5.4.1-675-g41ac26292f-dirty`
- Project name: `main`
- Compile time: Nov 27 2026 14:42:31
- ELF SHA256 (truncated in log): `6ae7b62eb…`

### Full-dump SHA256

A complete 16 MB `read_flash` dump hashes to:

```
90be36b7bbdcc88c029baafed7b3a5e7e7581161f14d29cd41da1eed80b70d05
```

> The partition table is **not** at the standard `0x8000` offset (the bytes there don't match the `0xAA50` magic), suggesting a custom bootloader layout or flash encryption — not yet mapped. The raw dump itself is not published (copyright + embedded vendor credentials); dump your own and verify against the hash above.

Reference boot log (normal + download mode): [docs/boot-log.txt](docs/boot-log.txt)

## Chip / memory (from boot log)

- ESP32-S3, rev v0.2, 240 MHz, dual-core (+ LP core)
- 8 MB octal PSRAM (AP_3v3), 120 MHz
- 16 MB quad flash (3.3 V), QIO
- Crystal: 40 MHz

## Notable libraries / components (from strings)

- **LiveKit** (`livekit-protocol-generated`, `lk_pub.cpp`, `lk_sub.cpp`, `joinUrl`, `TrackPublishedResponse`) — WebRTC audio signaling
- **WebRTC** AGC / NS (`WebRtcAgc_*`, `WebRtcNs_*`) — audio preprocessing
- **mbedTLS** — TLS transport
- **ESP-IDF** audio pipeline (I2S, ES8311 codec, NS4150 amp)
- **protobuf-c** — LiveKit signaling serialization
- **wakenet9s** (`wakenet9s_quantized_mc`) — on-device wake-word model present in strings

## Strings of interest

- Santa system prompt:
  `You are Santa Claus. Your job is to make kids across the world happy and experience the joy of Christmas.`
- Board profiles: `SANTA_MAGICAL_TELEPHONE_V1`, `SANTA_MAGICAL_TELEPHONE_V2`
- Flash flavor/variant logging: `santa firmware flavor=%s variant=%s build_id=%s app_version=%s`
- mDNS hostname: `santasmagicaltelephone.local`

## Cloud / network strings (see CLOUD.md for full map)

- `https://www.santasmagicaltelephone.com/api`
- `https://santa-s-magical-telephone-default-rtdb.firebaseio.com/devices`
- `https://santa-s-magical-telephone-default-rtdb.firebaseio.com/nonCallLogs`
- `https://firmware.santasmagicaltelephone.com/src_encryption.bin`
- `%s/rtc?protocol=%d&access_token=%s&auto_subscribe=true`
