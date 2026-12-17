from app.processor import process_aadhaar
from test_paddleocr import extract_ocr_data

front_image_path = "samples/aryan_aadhaar.png"
back_image_path = "samples/aryan_aadhaar.png"

result = process_aadhaar(
    front_image_path,
    back_image_path
)

print("\n========== FINAL RESULT ==========")
print(result)

front_data = extract_ocr_data(front_image_path)

print("\n========== DETECTED TEXT LINES ==========")

for line in front_data["text_lines"]:
    print(line)