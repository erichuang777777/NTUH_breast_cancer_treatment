"""Normalize visible lecture wording to common Taiwan medical usage."""

from pathlib import Path


PATH = Path(__file__).resolve().parents[1] / "BC-Complete.html"

# Longer phrases first to avoid partial replacements.
REPLACEMENTS = [
    ("局部治療去強化", "局部治療降階"),
    ("去強化", "降階治療"),
    ("相比於", "相較於"),
    ("相比", "相較於"),
    ("亞族群", "次族群"),
    ("亞組", "次族群"),
    ("臨床實踐", "臨床實務"),
    ("清晰投影", "高畫質投影"),
    ("絕對免除化療", "可明確省略化療"),
    ("標準後線選擇", "標準輔助治療"),
    ("身體形象", "身體意象"),
    ("高危", "高風險"),
    ("低危", "低風險"),
    ("中危", "中度風險"),
    ("臨床數據", "臨床資料"),
    ("延伸數據", "延伸資料"),
    ("數據圖示", "資料圖示"),
    ("數據表", "資料表"),
    ("數據", "資料"),
    ("淋巴腺", "淋巴結"),
    ("乳腺", "乳房"),
    ("患者", "病人"),
    ("病患", "病人"),
    ("序貫", "接續"),
    ("激活", "活化"),
    ("通過", "透過"),
]


text = PATH.read_text(encoding="utf-8")
counts = []
for source, target in REPLACEMENTS:
    count = text.count(source)
    if count:
        text = text.replace(source, target)
        counts.append((source, target, count))

PATH.write_text(text, encoding="utf-8", newline="\n")
for source, target, count in counts:
    print(f"{source} -> {target}: {count}")
