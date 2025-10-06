# Jtray1_assignment_6.py
# Student: Jalayah Ray
# Assignment 6: Contact Information Formatter
# Demonstrates mastery of string methods for data cleaning and formatting

# -------------------------------------------------------------
# Reads contact data separated by | until "DONE"
# Cleans and formats each contact using string methods
# Outputs a professional directory, summary, and printing format
# -------------------------------------------------------------

def clean_name(raw):
    """Proper-case the name and remove extra spaces"""
    return " ".join(raw.strip().split()).title()


def clean_phone(raw):
    """Extract digits and format as (XXX) XXX-XXXX"""
    digits = ""
    for c in raw:
        if c.isdigit():
            digits += c
    if len(digits) == 10:
        return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    return digits


def clean_email(raw):
    """Lowercase email and strip spaces"""
    return raw.strip().lower()


def clean_address(raw):
    """Proper case for address, capitalize state abbreviations"""
    # Split on commas to keep logical parts
    parts = [p.strip() for p in raw.strip().split(",")]
    cleaned_parts = []

    for part in parts:
        tokens = part.split()
        new_tokens = []
        for t in tokens:
            # Detect 2-letter alpha tokens (state abbreviations)
            if len(t) == 2 and t.isalpha():
                new_tokens.append(t.upper())
            else:
                new_tokens.append(t.title())
        cleaned_parts.append(" ".join(new_tokens))

    return ", ".join(cleaned_parts)


def format_directory(contacts):
    """Prints directory, summary, and formatted print section"""
    print("=== CONTACT DIRECTORY ===\n")
    for i, c in enumerate(contacts, start=1):
        print(f"CONTACT {i}:")
        print(f"Name:     {c['name']}")
        print(f"Phone:    {c['phone']}")
        print(f"Email:    {c['email']}")
        print(f"Address:  {c['address']}\n")

    print("=== DIRECTORY SUMMARY ===")
    print(f"Total contacts processed: {len(contacts)}\n")

    print("=== FORMATTED FOR PRINTING ===")
    for c in contacts:
        # Format: LastName, FirstName alignment
        name_parts = c['name'].split()
        if len(name_parts) > 1:
            last = name_parts[-1].replace(",", "")
            first = " ".join(name_parts[:-1])
            formatted_name = f"{last}, {first}"
        else:
            formatted_name = c['name']
        print(f"{formatted_name:<30}{c['phone']:<20}{c['email']}")


def main():
    contacts = []

    print("Enter contact information (format: name|phone|email|address):")
    while True:
        entry = input()
        if entry.strip().upper() == "DONE":
            break

        parts = entry.split("|")
        if len(parts) != 4:
            continue

        raw_name, raw_phone, raw_email, raw_address = parts
        contact = {
            "name": clean_name(raw_name),
            "phone": clean_phone(raw_phone),
            "email": clean_email(raw_email),
            "address": clean_address(raw_address),
        }
        contacts.append(contact)

    # Output all formatted sections
    format_directory(contacts)


if __name__ == "__main__":
    main()
