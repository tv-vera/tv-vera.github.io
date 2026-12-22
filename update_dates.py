import re
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

tz = ZoneInfo("Europe/Kyiv")
now = datetime.now(tz)

upload = now.replace(hour=0, minute=0, second=7, microsecond=0).isoformat()
start = upload
end = now.replace(hour=23, minute=59, second=55, microsecond=0).isoformat()

for path in Path(".").rglob("*"):
    if path.suffix.lower() not in (".html", ".htm"):
        continue

    content = path.read_text(encoding="utf-8")

    if '"@type": "VideoObject"' not in content:
        continue

    content = re.sub(
        r'"uploadDate"\s*:\s*"[^"]+"',
        f'"uploadDate": "{upload}"', content
    )

    content = re.sub(
        r'"startDate"\s*:\s*"[^"]+"',
        f'"startDate": "{start}"', content
    )

    content = re.sub(
        r'"endDate"\s*:\s*"[^"]+"',
        f'"endDate": "{end}"', content
    )

    path.write_text(content, encoding="utf-8")
    print("Updated:", path)
