# Universal Chat-to-Harness Handoff Output Contract

Whenever you finish research, prospect intelligence, or content strategy in ChatGPT or Gemini, append a JSON block matching `canonical/schemas/handoff-packet.schema.json`:

```json
{
  "packet_id": "pkt-YYYYMMDD-001",
  "created_at": "YYYY-MM-DDTHH:MM:SSZ",
  "source_system": "gemini-gem",
  "company": "qiq-ai",
  "target_agent": "05-sales-meeting-preparation",
  "summary": "Concise verified summary here",
  "provenance": [
    {
      "source": "https://verified-source-url-or-doc",
      "verified_at": "YYYY-MM-DD",
      "confidence": "verified"
    }
  ],
  "unknowns": ["Explicitly list missing facts instead of guessing"],
  "consent_verified": true,
  "payload": {}
}
```
