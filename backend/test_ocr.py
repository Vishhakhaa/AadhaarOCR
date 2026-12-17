
import pytesseract
import cv2

# Image paths
front_image_path = "samples/aadhaar_front.jpg"
back_image_path = "samples/aadhaar_back.png"

# Load both images
front_image = cv2.imread(front_image_path)
back_image = cv2.imread(back_image_path)

# Check whether both images loaded
if front_image is None:
    print("Front image not loaded")

elif back_image is None:
    print("Back image not loaded")

else:
    print("Both images loaded successfully")

    # Convert both images to grayscale
    front_gray = cv2.cvtColor(front_image, cv2.COLOR_BGR2GRAY)
    back_gray = cv2.cvtColor(back_image, cv2.COLOR_BGR2GRAY)


    # Apply Otsu thresholding
    ret_front, front_otsu = cv2.threshold(
        front_gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    ret_back, back_otsu = cv2.threshold(
        back_gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    # Front grayscale OCR
    front_gray_text = pytesseract.image_to_string(
        front_gray,
        lang="eng+hin",
        config="--tessdata-dir tessdata"
    )

    print("\n========== FRONT GRAYSCALE OCR ==========")
    print(front_gray_text)

    # Back grayscale OCR
    back_gray_text = pytesseract.image_to_string(
        back_gray,
        lang="eng+hin",
        config="--tessdata-dir tessdata"
    )

    print("\n========== BACK GRAYSCALE OCR ==========")
    print(back_gray_text)

    # Front Otsu OCR
    front_otsu_text = pytesseract.image_to_string(
        front_otsu,
        lang="eng+hin",
        config="--tessdata-dir tessdata"
    )

    print("\n========== FRONT OTSU OCR ==========")
    print(front_otsu_text)

    # Back Otsu OCR
    back_otsu_text = pytesseract.image_to_string(
        back_otsu,
        lang="eng+hin",
        config="--tessdata-dir tessdata"
    )

    print("\n========== BACK OTSU OCR ==========")
    print(back_otsu_text)

    
