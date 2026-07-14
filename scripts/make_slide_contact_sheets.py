"""Create readable contact sheets from browser-rendered slide screenshots."""

from pathlib import Path
import sys

from PIL import Image, ImageDraw


source = Path(sys.argv[1])
prefix = sys.argv[2]
destination = source.parent
files = sorted(source.glob("slide-*.png"))

thumb_width, thumb_height = 320, 240
columns, slides_per_sheet = 4, 21
rows = 6

for batch_start in range(0, len(files), slides_per_sheet):
    group = files[batch_start : batch_start + slides_per_sheet]
    sheet = Image.new(
        "RGB",
        (columns * thumb_width, rows * (thumb_height + 24)),
        "white",
    )
    draw = ImageDraw.Draw(sheet)
    for index, path in enumerate(group):
        image = Image.open(path).convert("RGB")
        image.thumbnail((thumb_width, thumb_height))
        x = (index % columns) * thumb_width
        y = (index // columns) * (thumb_height + 24)
        sheet.paste(image, (x, y))
        draw.text((x + 6, y + thumb_height + 3), path.stem, fill="black")
    batch_number = batch_start // slides_per_sheet + 1
    sheet.save(destination / f"{prefix}-{batch_number}.jpg", quality=90)
