import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog

import pymupdf

DPI = 150
JPEG_QUALITY = 75

root = tk.Tk()
root.withdraw()
selected = filedialog.askopenfilename(title="Select PDF to compress", filetypes=[("PDF files", "*.pdf")])
root.destroy()
if not selected:
    sys.exit("No file selected")

input_path = Path(selected)
output_path = input_path.with_name(f"{input_path.stem}_compressed.pdf")

src = pymupdf.open(input_path)
out = pymupdf.open()

for page in src:
    words = page.get_text("words")

    # Page image (handwriting and diagrams are rendered as pixels)
    jpeg = page.get_pixmap(dpi=DPI).tobytes("jpeg", jpg_quality=JPEG_QUALITY)
    new_page = out.new_page(width=page.rect.width, height=page.rect.height)
    new_page.insert_image(new_page.rect, stream=jpeg)

    # Invisible text (render_mode=3) at the original word positions keeps it searchable and selectable
    for x0, y0, x1, y1, word, *_ in words:
        if not word.isascii():
            continue  # Standard font can't draw non-ASCII characters
        height = y1 - y0
        new_page.insert_text((x0, y1 - 0.2 * height), word, fontsize=0.8 * height, render_mode=3)

out.save(output_path, garbage=4, deflate=True, deflate_images=True, deflate_fonts=True, compression_effort=100)
print(f"Saved {output_path}")
