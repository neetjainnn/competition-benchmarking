# Sample release tracker output (markdown + JSON block)
#
# This mimics what routine will write to runs/competitor-release-tracker/<date>.md
# The uploader pulls the last fenced ```json block from the file.

| Competitor | Feature | Description | Release Date | Source |
|-----------|---------|-------------|--------------|--------|
| Zerodha | FDs on Coin | **What:** FDs launched on Coin via Blostem. **Distribution:** GA. | 2026-04-09 | [Z-Connect](https://zerodha.com/z-connect/featured/fds-on-coin) |
| Sahi | Series B funding ($33M) | **What:** $33M Series B led by Accel Growth. **Strategic signal:** First major funding since launch. | 2026-04-29 | [press](https://example.com/sahi-series-b) |

```json
{
  "skill": "competitor-release-tracker",
  "run_date": "2026-05-05",
  "rows": [
    {
      "competitor": "Zerodha",
      "feature_name": "FDs on Coin",
      "description": "**What:** FDs launched on Coin via Blostem.\n**Distribution:** GA.",
      "release_date": "2026-04-09",
      "source_url": "https://zerodha.com/z-connect/featured/fds-on-coin",
      "source_type": "official_blog",
      "is_upcoming": false
    },
    {
      "competitor": "Sahi",
      "feature_name": "Series B funding ($33M)",
      "description": "**What:** $33M Series B led by Accel Growth.\n**Strategic signal:** First major funding since launch.",
      "release_date": "2026-04-29",
      "source_url": "https://example.com/sahi-series-b",
      "source_type": "press_release",
      "is_upcoming": false
    }
  ]
}
```

Want me to dig deeper on any of these?
