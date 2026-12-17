
import re
def normalize_text(text):
    text = text.strip().lower()
    text = re.sub(r"\s+", " ", text)
    return text


def extract_aadhaar_number(text_lines):
    digit_groups = []

    for line in text_lines:

        normalized_line = normalize_text(line)

        excluded_keywords = [
            "dob", "d0b", "date", "birth",
            "pin", "reference", "code"
        ]

        if any(keyword in normalized_line for keyword in excluded_keywords):
            continue

        groups = re.findall(r"(?<!\d)\d{4}(?!\d)", line)

        digit_groups.extend(groups)

    for i in range(len(digit_groups) - 2):

        aadhaar_number = "".join(digit_groups[i:i + 3])

        if len(aadhaar_number) == 12:
            return aadhaar_number

    return None


def extract_dob(text_lines):

    # Support DD-MM-YYYY and DD/MM/YYYY
    date_pattern = r"\b\d{2}[-/]\d{2}[-/]\d{4}\b"

    keywords = [
        "dob",
        "d0b",
        "date of birth",
        "जन्म तारीख",
        "जन्म तिथि"
    ]

    for line in text_lines:

        normalized_line = normalize_text(line)

        if any(keyword in normalized_line for keyword in keywords):

            match = re.search(date_pattern, line)

            if match:
                return match.group()

    return None


def extract_gender(text_lines):

    for line in text_lines:

        normalized_line = normalize_text(line)

        if re.search(r"\bfemale\b", normalized_line):
            return "Female"

        elif re.search(r"\bmale\b", normalized_line):
            return "Male"

    return None


def extract_name(text_lines):

    excluded_keywords = [
        "dob", "d0b", "date", "birth",
        "male", "female", "gender",
        "address", "pin", "code",
        "enrollment", "aadhaar",
        "d/o", "s/o", "w/o"
    ]

    # Handle the letter-style "To." section
    for i, line in enumerate(text_lines):

        normalized_line = normalize_text(line)

        if re.fullmatch(r"to\.?", normalized_line):

            # Search the following lines for the English name
            for next_line in text_lines[i + 1:i + 5]:

                normalized_next = normalize_text(next_line)

                if not normalized_next:
                    continue

                if any(keyword in normalized_next for keyword in excluded_keywords):
                    break

                # Prefer the English-script name
                if re.search(r"[a-zA-Z]", next_line):
                    return next_line.strip()

    # Handle normal Name / नाम labels
    for i, line in enumerate(text_lines):

        normalized_line = normalize_text(line)

        # Match actual नाम label, not नामांकन
        has_hindi_name = bool(
            re.search(r"(?<![^\s/:])नाम(?![^\s/:])", normalized_line)
        )

        has_english_name = bool(
            re.search(r"\bname\b", normalized_line)
        )

        if has_hindi_name or has_english_name:

            if i + 1 < len(text_lines):

                name = text_lines[i + 1].strip()
                normalized_name = normalize_text(name)

                if not normalized_name:
                    continue

                if any(keyword in normalized_name for keyword in excluded_keywords):
                    continue

                return name

    return None


def extract_address(text_lines):

    excluded_keywords = [
        "aadhaar", "www", "http",
        "uidai", "help@", "dob",
        "name", "male", "female",
        "reference", "ref:", "government",
        "your aadhaar", "barcode"
    ]

    address_lines = []

    # First, try the normal Address / पता label
    address_start = None

    for i, line in enumerate(text_lines):

        normalized_line = normalize_text(line)

        if re.search(r"\baddress\b", normalized_line) or re.search(
            r"(?<![^\s/:])पता(?![^\s/:])", normalized_line
        ):
            address_start = i + 1
            break

    # If no address label exists, use the letter-style D/O section
    if address_start is None:

        for i, line in enumerate(text_lines):

            normalized_line = normalize_text(line)

            if re.search(r"\b(d/o|s/o|w/o)\b", normalized_line):
                address_start = i + 1
                break

    if address_start is None:
        return None

    # Collect consecutive address lines
    for line in text_lines[address_start:]:

        normalized_line = normalize_text(line)

        if not normalized_line:
            break

        if any(keyword in normalized_line for keyword in excluded_keywords):
            break

        # Stop at phone numbers
        if re.fullmatch(r"[\d\s+-]{10,}", normalized_line):
            break

        # Stop at barcode/reference-like codes
        if re.search(r"\bref\b", normalized_line):
            break

        address_lines.append(line.strip())

    return " ".join(address_lines) if address_lines else None


def extract_all_fields(text_lines, aadhaar_number=None):

    return {
        "aadhaar_number": aadhaar_number,
        "dob": extract_dob(text_lines),
        "gender": extract_gender(text_lines),
        "name": extract_name(text_lines),
        "address": extract_address(text_lines)
    }
