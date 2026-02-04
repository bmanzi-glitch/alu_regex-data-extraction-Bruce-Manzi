import re
import sys

def get_emails(text_data):
    pattern = r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'
    found_emails = re.findall(pattern, text_data)
    return list(set(found_emails))

def get_phone_numbers(text_data):
    pattern = r'(?:\+250[\s-]?|0)7[2389]\d[\s-]?\d{3}[\s-]?\d{3}'
    matches = re.findall(pattern, text_data)
    cleaned_phones = []
    for ph in matches:
        ph_clean = re.sub(r'[\s-]', '', ph)
        if len(ph_clean.replace('+','')) in [10, 12]:
            cleaned_phones.append(ph)
    return list(set(cleaned_phones))

def get_credit_cards(text_data):
    pattern = r'\b(?:\d{4}[\s-]?){3}\d{4}\b'
    matches = re.findall(pattern, text_data)
    masked_cards = []
    for card in matches:
        card_clean = re.sub(r'[\s-]', '', card)
        if len(card_clean) == 16:
            masked = f"**** **** **** {card_clean[-4:]}"
            masked_cards.append(masked)
    return list(set(masked_cards))

def get_times(text_data):
    pattern_12 = r'\b(?:1[0-2]|0?[1-9]):[0-5][0-9]\s?[APap][Mm]\b'
    pattern_24 = r'\b(?:2[0-3]|[01]?[0-9]):[0-5][0-9]\b'
    combined_pattern = f"({pattern_12})|({pattern_24})"
    matches = re.findall(combined_pattern, text_data)
    extracted_times = []
    for match in matches:
        if match[0]:
            extracted_times.append(match[0])
        elif match[1]:
            extracted_times.append(match[1])
    return list(set(extracted_times))

def run_extraction(file_path):
    try:
        with open(file_path, 'r') as file_obj:
            data = file_obj.read()
        print(f"--- Data Extraction Report: {file_path} ---")
        emails = get_emails(data)
        phones = get_phone_numbers(data)
        cards = get_credit_cards(data)
        times = get_times(data)
        print(f"\n[+] Extracted Emails ({len(emails)} found):")
        for e in emails:
            print(f"  - {e}")
        print(f"\n[+] Extracted Phone Numbers ({len(phones)} found):")
        for p in phones:
            print(f"  - {p}")
        print(f"\n[+] Extracted Credit Cards ({len(cards)} found):")
        if not cards:
            print("  - None found (or all invalid)")
        else:
            print("  - [SECURE] Sensitive data masked:")
            for c in cards:
                print(f"  - {c}")
        print(f"\n[+] Extracted Times ({len(times)} found):")
        for t in times:
            print(f"  - {t}")
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
    except Exception as ex:
        print(f"An unexpected error occurred: {ex}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python regex_extractor.py <input_file>")
        print("Example: python regex_extractor.py sample_input.txt")
    else:
        run_extraction(sys.argv[1])

        
