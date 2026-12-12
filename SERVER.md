# Running your own server

The phone is a **LiveKit** WebRTC client: on a call it fetches a LiveKit room (`joinUrl` + `token`) from the cloud API, then streams OPUS audio through that room. The cloud runs the Santa AI (STT → LLM → TTS). To replace the cloud with your own Santa AI, there are two paths.

## Path A — Reflash with open-source firmware (recommended)

This board is an **ESP32-S3 + ES8311 + NS4150** — the same hardware family as the popular *xiaozhi* open-source AI-phone boards, for which a whole open-firmware ecosystem already exists.

1. **Dump the stock firmware first** (see HARDWARE.md) so you can restore it.
2. Flash an open firmware (xiaozhi-esp32 or a fork) via the J4 header.
3. Point it at your own server (these firmwares use a simple WebSocket/HTTP audio protocol).

Pros: full control, no cloud dependency. Cons: you replace the stock firmware.

## Path B — DNS redirection (no reflash)

The firmware exposes a `skip_cert_common_name_check` option and accepts `roomUrl`/`token` from the API response, so it can be aimed at self-hosted services without touching flash:

1. Run your own **LiveKit** server (open source, self-hostable).
2. Run a small API that returns a valid `{roomUrl, token}` — mimic `POST https://www.santasmagicaltelephone.com/api`.
3. Redirect the phone's cloud domains to your servers (router DNS, hosts file, or captive DNS).
4. Connect your own STT/LLM/TTS into the LiveKit room.

Pros: stock firmware untouched. Cons: more moving parts (LiveKit + API + DNS).

## Reference server (STT → LLM → TTS)

A minimal self-hosted Santa stack:

- **STT** — faster-whisper (local) or the Groq Whisper API
- **LLM** — any OpenAI-compatible API (DeepSeek, Ollama/Qwen, GLM), system prompt:
  `You are Santa Claus. Your job is to make kids across the world happy and experience the joy of Christmas.`
- **TTS** — edge-tts (free) or ElevenLabs (best Santa voice)
- **Transport** — WebSocket audio (phone ↔ server)

A working reference implementation (Groq Whisper → DeepSeek Santa → edge-tts, hold-to-talk over WebSocket) is kept at `~/santaphone/` in the author's environment. It pairs with Path A firmware (which speaks a simple WebSocket protocol) rather than the stock LiveKit client.
