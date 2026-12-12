# Cloud architecture

The phone is **silent on the network when idle** — it only connects to the cloud when a call is triggered (lift handset + press button).

## Endpoints

| Purpose | URL |
|---|---|
| Main API | `https://www.santasmagicaltelephone.com/api` |
| Firebase RTDB — devices | `https://santa-s-magical-telephone-default-rtdb.firebaseio.com/devices` |
| Firebase RTDB — call logs | `https://santa-s-magical-telephone-default-rtdb.firebaseio.com/nonCallLogs` |
| OTA firmware | `https://firmware.santasmagicaltelephone.com/src_encryption.bin` |
| NTP | `time.google.com` / `pool.ntp.org` |

## API request headers

```
Content-Type: application/json
x-api-key: <key>
X-Device-Id: <device id>
X-Firmware-Version: 2.0.2
```

## Call flow (reconstructed)

1. Device posts state/call logs to Firebase RTDB (`/devices`, `/nonCallLogs`) using a **legacy secret** (`?auth=<secret>`).
2. Device calls the main API and receives a **LiveKit room** (`joinUrl` + `token`).
3. Device joins the LiveKit WebRTC room:
   `%s/rtc?protocol=%d&access_token=%s&auto_subscribe=true`
4. Two-way audio over WebRTC (OPUS); the cloud runs STT → Santa LLM → TTS.

The firmware is a LiveKit client (`lk_pub.cpp` / `lk_sub.cpp`) with on-device WebRTC audio preprocessing (AGC/NS) and the ES8311/NS4150 audio chain.

## Embedded credentials — ⚠ security note

These are **vendor-embedded and identical in every shipped device** — not user-specific. They are trivially extracted from the firmware dump. The vendor should rotate them; the RTDB secret is a legacy Firebase secret that grants read/write to `/devices` and `/nonCallLogs`.

- Firebase RTDB legacy secret (`?auth=`): *redacted — vendor-embedded, identical across devices; extractable from the firmware*
- API key material: *redacted — vendor-embedded, identical across devices; extractable from the firmware*

Treat responsibly — the call-log table can contain metadata for real devices.

### On-device NVS (plaintext)

The NVS partition stores the configured WiFi credentials in **plaintext** (NVS encryption is not enabled): `sta.ssid` + `sta.pswd`, plus the device serial (`key1`). Anyone who dumps the flash can read the owner's home WiFi password. Values redacted.

## Local provisioning / setup portal

- AP mode: SSID **`Santa Phone`**, captive portal at `http://192.168.4.1` (also `santasmagicaltelephone.local`)
- Endpoints:
  - `GET /version` → `2.0.2`
  - `GET /read_key` → device key (e.g. `XXPN48M9TCZT`)
  - `GET /wifi_list`
  - `GET /wifi_status`
  - `POST /wifi_data` → `{"wifi_ssid": "...", "wifi_passwd": "..."}`
- WiFi: 2.4 GHz only
- Provisioning is browser-based (no companion app); account/billing is Shopify-backed
