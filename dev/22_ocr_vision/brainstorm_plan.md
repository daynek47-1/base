# Brainstorm: OCR / Vision Parsing

## Objective
Extract data from promotional banners that isn't present in the HTML text.

## Logic
- **Trigger:** If `bonus_amount` is 0 but an image exists in the bonus card.
- **Process:**
  - Download the image.
  - Pass to `pytesseract` or a lightweight ONNX model.
  - Regex match for currency symbols (`$`, `€`) and numbers.
- **Integration:** Update the `bonus` dictionary with the extracted amount.

## Tech Stack
- `pytesseract` (requires Tesseract binary).
- `Pillow`.
