
from paddleocr import PaddleOCR
from app.validation import validate_extracted_fields

from app.text_utils import extract_all_fields
from app.number_extractor import (
    extract_numeric_candidates,
    group_numeric_candidates,
    filter_aadhaar_candidates
)


# Initialize PaddleOCR
ocr = PaddleOCR(
    lang="hi",
    device="cpu",
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False,
    enable_mkldnn=False
)


# Image paths
front_image_path = "samples/sample3front.jpg"
back_image_path = "samples/sample3back.jpg"


# Extract OCR data
def extract_ocr_data(image_path):

    results = ocr.predict(
        image_path,
        return_word_box=True
    )

    for result in results:

        return {
            "text_lines": result["rec_texts"],
            "confidences": result["rec_scores"],
            "line_boxes": result["rec_boxes"],
            "words": result["text_word"],
            "word_boxes": result["text_word_boxes"]
        }


# Print line-level OCR details
def print_ocr_details(ocr_data):

    for text, confidence, box in zip(
        ocr_data["text_lines"],
        ocr_data["confidences"],
        ocr_data["line_boxes"]
    ):

        print(f"Text: {text}")
        print(f"Confidence: {confidence}")
        print(f"Bounding Box: {box}")
        print("-" * 40)


# Print word-level OCR details
def print_word_details(ocr_data):

    for word, box in zip(
        ocr_data["words"],
        ocr_data["word_boxes"]
    ):

        print(f"Word: {word}")
        print(f"Bounding Box: {box}")
        print("-" * 40)


# Process and inspect an image
def process_image(image_path, image_name):

    print(f"\n========== {image_name} IMAGE OCR ==========")

    ocr_data = extract_ocr_data(image_path)

    print("\n========== LINE-LEVEL DATA ==========")
    print_ocr_details(ocr_data)

    print("\n========== WORD-LEVEL DATA ==========")
    print_word_details(ocr_data)

    print("\n========== OCR DATA STRUCTURE ==========")
    print(ocr_data.keys())

    return ocr_data


def print_numeric_line_boxes(ocr_data):

    text_lines = ocr_data["text_lines"]
    line_boxes = ocr_data["line_boxes"]

    for text, box in zip(text_lines, line_boxes):

        if any(char.isdigit() for char in text):

            print(f"Text: {text}")
            print(f"Bounding Box: {box.tolist()}")
            print("-" * 40)


# # Process front and back images
# front_data = process_image(front_image_path, "FRONT")
# back_data = process_image(back_image_path, "BACK")


# # Extract numeric candidates
# front_candidates = extract_numeric_candidates(front_data)
# back_candidates = extract_numeric_candidates(back_data)


# # Group numeric candidates
# front_groups = group_numeric_candidates(front_candidates)
# back_groups = group_numeric_candidates(back_candidates)


# # Filter Aadhaar number candidates
# front_filtered = filter_aadhaar_candidates(front_candidates)
# back_filtered = filter_aadhaar_candidates(back_candidates)


# # Print filtered Aadhaar numbers
# print("\n========== FRONT FILTERED ==========")
# print(front_filtered)

# print("\n========== BACK FILTERED ==========")
# print(back_filtered)


# # Extract all fields using the new Aadhaar number extraction
# front_fields = extract_all_fields(
#     front_data["text_lines"],
#     front_filtered[0] if front_filtered else None
# )

# back_fields = extract_all_fields(
#     back_data["text_lines"],
#     back_filtered[0] if back_filtered else None
# )


# # Print combined fields
# print("\n========== FRONT FIELDS ==========")
# print(front_fields)

# print("\n========== BACK FIELDS ==========")
# print(back_fields)


# # Validate extracted fields
# front_validation = validate_extracted_fields(front_fields)
# back_validation = validate_extracted_fields(back_fields)


# # Print validation results
# print("\n========== FRONT VALIDATION ==========")
# print(front_validation)

# print("\n========== BACK VALIDATION ==========")
# print(back_validation)


from app.processor import process_aadhaar

result = process_aadhaar(
    "samples/sample3front.jpg",
    "samples/sample3back.jpg"
)

print("\n========== FINAL RESULT ==========")
print(result)