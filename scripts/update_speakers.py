from pathlib import Path


html_path = Path(__file__).resolve().parents[1] / "BC-Complete.html"
text = html_path.read_text(encoding="utf-8")

visible_old = "王明暘醫師　Ming-Yang Wang, MD"
visible_new = "黃祥瑋醫師／王明暘醫師"
note_old = "台大醫院外科部乳房醫學中心暨癌醫中心醫院，王明暘醫師。本章"
note_new = "台大醫院外科部乳房醫學中心暨癌醫中心醫院，黃祥瑋醫師／王明暘醫師。本章"

visible_count = text.count(visible_old)
note_count = text.count(note_old)
if visible_count != 6 or note_count != 1:
    raise SystemExit(
        f"Unexpected speaker counts: visible={visible_count}, presenter_note={note_count}"
    )

text = text.replace(visible_old, visible_new).replace(note_old, note_new)
html_path.write_text(text, encoding="utf-8")
print(f"Updated {visible_count} visible speaker labels and {note_count} presenter note.")
