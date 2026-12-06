# compress-rasterize-pdf

a vibe coded project ✨

## what it does

ever have a 50mb pdf that's just pictures of text? this tool smashes it down by rasterizing each page as a jpeg and then overlaying invisible searchable text on top. so you get:

- tiny file sizes (we're talking 10-20% of the original)
- still searchable and selectable text
- no fancy architecture, just vibes

## how to use it

```bash
python -m pip install -r requirements.txt
python compress.py
```

picks a pdf from your file browser, compresses it, saves it as `{filename}_compressed.pdf` in the same folder.

## the vibe

this is not a formally architected solution. it's just:
- 41 lines of python
- a file picker dialog
- pymupdf doing the heavy lifting
- a few magic numbers that seemed to work (150 dpi, 75% jpeg quality)

no fancy error handling. no config files. no frameworks. just open pdf → rasterize pages → add invisible text → save compressed pdf. if it works for you, it works.

## why it works

most text-heavy pdfs are bloated because they embed high-quality images and text separately. this approach:

1. renders each page at 150 dpi (good enough for screen reading)
2. compresses the resulting image as jpeg
3. overlays the original text as invisible text (render_mode=3) so the pdf stays searchable

result: looks fine, reads fine, searches fine, tiny file.

(non-ascii characters get skipped because the standard font can't render them, but that's fine for most cases)

## requirements

see requirements.txt — mostly just pymupdf and its dependencies
