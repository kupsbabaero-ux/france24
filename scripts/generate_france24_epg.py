import datetime
import xml.etree.ElementTree as ET
from pathlib import Path

CHANNEL_ID = "france24"
CHANNEL_NAME = "France 24"
CHANNEL_ICON = "https://example.com/france24.png"  # optional

TIMEZONE_OFFSET = "+0800"  # PHT (UTC+8)

# 12-hour schedule format (start_hour_24, duration_hours, title)
DAILY_SCHEDULE = [
    (0, 1, "France 24"),
    (1, 1, "France 24"),
    (2, 1, "France 24"),
    (3, 1, "France 24"),
    (4, 1, "France 24"),
    (5, 1, "France 24"),
    (6, 1, "France 24"),
    (7, 1, "France 24"),
    (8, 1, "France 24"),
    (9, 1, "France 24"),
    (10, 1, "France 24"),
    (11, 1, "France 24"),
    (12, 1, "France 24"),
    (13, 1, "France 24"),
    (14, 1, "France 24"),
    (15, 1, "France 24"),
    (16, 1, "France 24"),
    (17, 1, "France 24"),
    (18, 1, "France 24"),
    (19, 1, "France 24"),
    (20, 1, "France 24"),
    (21, 1, "France 24"),
    (22, 1, "France 24"),
    (23, 1, "France 24"),
]


def fmt_xmltv(dt: datetime.datetime) -> str:
    return dt.strftime("%Y%m%d%H%M%S") + f" {TIMEZONE_OFFSET}"


def main() -> None:
    tz = datetime.timezone(datetime.timedelta(hours=8))
    now_local = datetime.datetime.now(tz)
    day_start = now_local.replace(hour=0, minute=0, second=0, microsecond=0)

    tv = ET.Element("tv", attrib={"generator-info-name": "france24-epg-action"})

    ch = ET.SubElement(tv, "channel", attrib={"id": CHANNEL_ID})
    display = ET.SubElement(ch, "display-name")
    display.text = CHANNEL_NAME
    icon = ET.SubElement(ch, "icon", attrib={"src": CHANNEL_ICON})
    icon.attrib["width"] = "512"

    for start_hour, duration_hours, title_text in DAILY_SCHEDULE:
        start_dt = day_start + datetime.timedelta(hours=start_hour)
        stop_dt = start_dt + datetime.timedelta(hours=duration_hours)

        prog = ET.SubElement(
            tv,
            "programme",
            attrib={
                "start": fmt_xmltv(start_dt),
                "stop": fmt_xmltv(stop_dt),
                "channel": CHANNEL_ID,
            },
        )
        title = ET.SubElement(prog, "title", attrib={"lang": "en"})
        title.text = title_text

    out_path = Path("epg/france24.xml")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    tree = ET.ElementTree(tv)
    ET.indent(tree, space="  ")
    tree.write(out_path, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    main()
