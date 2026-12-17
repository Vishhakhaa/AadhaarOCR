
# image = Image.open('sample_document.png')
# cv_image = cv2.imread("sample_document.png")

# if cv_image is None:
#     print("Image not Loaded")
# else:
#     print("Image Loaded Successfully")
#     print(cv_image.shape)
#     gray_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
#     print(gray_image.shape)
#     cv2.imwrite("grayscale_document.png", gray_image)

#     # Proportional resizing
#     height, width = gray_image.shape

#     scale = 0.5

#     new_height = int(height * scale)
#     new_width = int(width * scale)

#     resized_image = cv2.resize(gray_image, (new_width, new_height))

#     print("Resized dimensions:", resized_image.shape)

#     saved = cv2.imwrite("resized_document.png", resized_image)
#     print("Resized image saved:", saved)

#     ret, threshold_image = cv2.threshold(
#         gray_image,
#         127,
#         255,
#         cv2.THRESH_BINARY
#     )
#     saved_threshold_image=cv2.imwrite("threshold_document.png", threshold_image)

#     # Adaptive Thresold 
#     adaptive_threshold_image=cv2.adaptiveThreshold(gray_image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11,2)
#     print(adaptive_threshold_image.shape, "adaptive")
#     saved_adaptiveThreshold_image=cv2.imwrite("adaptive_threshold_document.png", adaptive_threshold_image)
#     print("saved_adaptiveThreshold_image", saved_adaptiveThreshold_image)

#     denoised_image=cv2.medianBlur(gray_image, 3)
#     print(denoised_image.shape)
#     denoised_document=cv2.imwrite("denoised_document.png", denoised_image)

#     print("Denoised image saved:", denoised_document)

#     print("Threshold value:", ret)
#     print("Threshold image dimensions:", threshold_image.shape)
#     print("Threshold image saved:", saved_threshold_image)

# # 1. Original Image OCR
# print("\n========== Original Image OCR ==========")
# original_text = pytesseract.image_to_string(image)
# print(original_text)


# # 2. Grayscale Image OCR
# print("\n========== Grayscale Image OCR ==========")
# gray_text = pytesseract.image_to_string(gray_image)
# print(gray_text)


# # 3. Threshold Image OCR
# print("\n========== Threshold Image OCR ==========")
# threshold_text = pytesseract.image_to_string(threshold_image)
# print(threshold_text)


# # 4. Denoised Image OCR
# print("\n========== Denoised Image OCR ==========")
# denoised_text = pytesseract.image_to_string(denoised_image)
# print(denoised_text)

# # 5. Adaptive Image
# print("\n========== Adaptive Image OCR ==========")
# adaptive_text = pytesseract.image_to_string(adaptive_threshold_image)
# print(adaptive_text)

# # print(extracted_text)