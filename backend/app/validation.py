
import re


def validate_extracted_fields(fields):

    errors = []

    # Validate Aadhaar number
    aadhaar_number = fields.get("aadhaar_number")

    if aadhaar_number is not None:

        if not aadhaar_number.isdigit() or len(aadhaar_number) != 12:
            errors.append("Invalid Aadhaar number")


    # Validate name
    name = fields.get("name")

    if name is not None and not name.strip():
        errors.append("Name cannot be empty")


    # Validate DOB
    dob = fields.get("dob")

    if dob is not None:

        if not re.fullmatch(r"\d{2}-\d{2}-\d{4}", dob):
            errors.append("Invalid DOB format")


    # Validate gender
    gender = fields.get("gender")

    if gender is not None:

        if gender not in ["Male", "Female"]:
            errors.append("Invalid gender")


    # Validate address
    address = fields.get("address")

    if address is not None and not address.strip():
        errors.append("Address cannot be empty")


    return {
        "is_valid": len(errors) == 0,
        "errors": errors
    }
