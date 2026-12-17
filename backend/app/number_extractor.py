

import re


def extract_numeric_candidates(ocr_data):

    candidates = []

    text_lines = ocr_data["text_lines"]
    confidences = ocr_data["confidences"]
    line_boxes = ocr_data["line_boxes"]

    for text, confidence, box in zip(
        text_lines,
        confidences,
        line_boxes
    ):

        # Normalize text for case-insensitive matching
        normalized_text = text.lower()

        # Skip DOB, D0B and date-related lines
        if any(keyword in normalized_text for keyword in ["dob", "d0b", "date"]):
            continue

        # Extract individual digit groups
        digit_groups = re.findall(r"\d+", text)

        if not digit_groups:
            continue

        # Combine digit groups from the same OCR line
        digits = "".join(digit_groups)

        # Convert bounding box to Python list
        box = box.tolist() if hasattr(box, "tolist") else list(box)

        # Calculate bounding box center
        x_min, y_min, x_max, y_max = box

        center_x = (x_min + x_max) / 2
        center_y = (y_min + y_max) / 2

        candidate = {
            "text": text,
            "digit_groups": digit_groups,
            "digits": digits,
            "confidence": float(confidence),
            "box": box,
            "center": [center_x, center_y],
            "digit_count": len(digits)
        }

        candidates.append(candidate)

    return candidates


def group_numeric_candidates(candidates, y_threshold=30):

    groups = []

    # Sort candidates by their vertical center
    sorted_candidates = sorted(
        candidates,
        key=lambda candidate: candidate["center"][1]
    )

    for candidate in sorted_candidates:

        candidate_y = candidate["center"][1]

        matched_group = False

        # Check whether candidate belongs to an existing group
        for group in groups:

            group_y = sum(
                item["center"][1] for item in group
            ) / len(group)

            if abs(candidate_y - group_y) <= y_threshold:

                group.append(candidate)
                matched_group = True
                break

        # Create a new group if no matching group exists
        if not matched_group:
            groups.append([candidate])

    # Sort candidates within each group from left to right
    for group in groups:

        group.sort(
            key=lambda candidate: candidate["center"][0]
        )

    return groups





def filter_aadhaar_candidates(candidates):

    filtered_candidates = []

    # Group candidates based on vertical positions
    groups = group_numeric_candidates(candidates)

    for group in groups:

        digit_groups = []

        # Process candidates from left to right
        for candidate in group:

            # Exclude postal box references
            if "box" in candidate["text"].lower():
                continue

            # Keep exactly four-digit groups
            for digits in candidate["digit_groups"]:

                if len(digits) == 4 and digits.isdigit():
                    digit_groups.append({
                        "digits": digits,
                        "center": candidate["center"]
                })

        # Combine three four-digit groups
        if len(digit_groups) == 3:

            aadhaar_number = "".join(
                candidate["digits"] for candidate in digit_groups
            )

            filtered_candidates.append(aadhaar_number)

    return filtered_candidates
