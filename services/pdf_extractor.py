import pymupdf
import pytesseract
from PIL import Image, ImageOps
from io import BytesIO

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def run_ocr(image):
    data = pytesseract.image_to_data(
        image,
        config="--psm 12",
        output_type=pytesseract.Output.DICT
    )

    text_parts = []
    confidences = []

    for text, confidence in zip(
        data["text"],
        data["conf"]
    ):
        text = text.strip()

        if text:
            text_parts.append(text)

            try:
                confidence = float(confidence)

                if confidence >= 0:
                    confidences.append(confidence)

            except ValueError:
                pass

    text = " ".join(text_parts)

    if confidences:
        confidence = sum(confidences) / len(confidences)
    else:
        confidence = 0

    return text, confidence


def extract_page(page):
    text = page.get_text()

    if text.strip():
        return {
            "text": text.strip(),
            "used_ocr": False,
            "confidence": 100
        }

    matrix = pymupdf.Matrix(4, 4)

    pixmap = page.get_pixmap(
        matrix=matrix,
        alpha=False
    )

    image_bytes = pixmap.tobytes("png")

    image = Image.open(
        BytesIO(image_bytes)
    )

    image = ImageOps.grayscale(image)
    image = ImageOps.autocontrast(image)

    rotations = [0, -90, 90, 180]

    best_text = ""
    best_confidence = -1

    for angle in rotations:
        rotated_image = image.rotate(
            angle,
            expand=True
        )

        ocr_text, confidence = run_ocr(
            rotated_image
        )

        if confidence > best_confidence:
            best_text = ocr_text
            best_confidence = confidence

    return {
        "text": best_text.strip(),
        "used_ocr": True,
        "confidence": best_confidence
    }


def extract_text_from_pdf(uploaded_file):
    document = pymupdf.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    )

    pages = []
    full_text_parts = []

    for page_number, page in enumerate(
        document,
        start=1
    ):
        page_result = extract_page(page)

        page_text = page_result["text"]

        if page_text:
            full_text_parts.append(page_text)

        pages.append({
            "page_number": page_number,
            "text": page_text,
            "used_ocr": page_result["used_ocr"],
            "confidence": page_result["confidence"]
        })

    document.close()

    full_text = "\n\n".join(full_text_parts)

    ocr_pages = [
        page for page in pages
        if page["used_ocr"]
    ]

    if not full_text.strip():
        return {
            "text": "",
            "pages": pages,
            "used_ocr": False,
            "confidence": 0,
            "status": "failed"
        }

    if ocr_pages:
        confidence_values = [
            page["confidence"]
            for page in ocr_pages
        ]

        confidence = sum(
            confidence_values
        ) / len(confidence_values)

        if confidence >= 75:
            status = "good"
        elif confidence >= 50:
            status = "warning"
        else:
            status = "poor"

        used_ocr = True

    else:
        confidence = 100
        status = "good"
        used_ocr = False

    return {
        "text": full_text.strip(),
        "pages": pages,
        "used_ocr": used_ocr,
        "confidence": confidence,
        "status": status
    }