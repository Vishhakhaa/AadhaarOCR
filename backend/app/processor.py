
from paddleocr import PaddleOCR

from app.number_extractor import (
    extract_numeric_candidates,
    group_numeric_candidates,
    filter_aadhaar_candidates
)

from app.text_utils import extract_all_fields

from app.validation import validate_extracted_fields


# Initialize PaddleOCR once
ocr = PaddleOCR(
    lang="hi",
    device="cpu",
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False,
    enable_mkldnn=False
)


def extract_ocr_data(image_path):

    results = ocr.predict(image_path, return_word_box=True)

    if not results:
        raise ValueError(f"OCR failed for image: {image_path}")

    result = results[0]

    return {
        "text_lines": result["rec_texts"],
        "confidences": result["rec_scores"],
        "line_boxes": result["rec_boxes"],
        "words": result["text_word"],
        "word_boxes": result["text_word_boxes"]
    }


def extract_aadhaar_from_image(ocr_data):

    candidates = extract_numeric_candidates(ocr_data)

    # grouped_candidates = group_numeric_candidates(candidates)

    aadhaar_candidates = filter_aadhaar_candidates(candidates)

    return aadhaar_candidates[0] if aadhaar_candidates else None


def process_aadhaar(front_image_path, back_image_path):

    # Step 1: Perform OCR on both images
    front_data = extract_ocr_data(front_image_path)
    back_data = extract_ocr_data(back_image_path)

    # Step 2: Extract Aadhaar numbers
    front_aadhaar = extract_aadhaar_from_image(front_data)
    back_aadhaar = extract_aadhaar_from_image(back_data)

    # Step 3: Extract all fields
    front_fields = extract_all_fields(
        front_data["text_lines"],
        front_aadhaar
    )

    back_fields = extract_all_fields(
        back_data["text_lines"],
        back_aadhaar
    )

    # Step 4: Validate extracted fields
    front_validation = validate_extracted_fields(front_fields)
    back_validation = validate_extracted_fields(back_fields)

    # Step 5: Return combined result
    return {
        "front": {
            "fields": front_fields,
            "validation": front_validation
        },
        "back": {
            "fields": back_fields,
            "validation": back_validation
        }
    }
