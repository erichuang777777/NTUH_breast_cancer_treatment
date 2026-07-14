"""Remove the superseded six-slide evidence appendix from the HTML source."""

from pathlib import Path


path = Path(__file__).resolve().parents[1] / "BC-Complete.html"
text = path.read_text(encoding="utf-8")
start_marker = '    <section data-label="85 2026證據更新：局部治療">'
end_marker = "  </deck-stage>"

start = text.find(start_marker)
if start < 0:
    print("obsolete appendix already removed")
else:
    end = text.find(end_marker, start)
    if end < 0:
        raise RuntimeError("deck-stage closing tag not found")
    text = text[:start] + text[end:]
    path.write_text(text, encoding="utf-8", newline="\n")
    print("removed obsolete slides 85–90")
