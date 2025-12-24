# CodeAlpha Internship - Task 3 
# Project: Email Extractor Automation Tool

import re

def extract_emails(filename):
    try:
        with open(filename, "r") as file:
            data = file.read()

        emails = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", data)
        return list(set(emails))

    except FileNotFoundError:
        print(" File not found!")
        return []

def main():
    print("\n EMAIL EXTRACTOR AUTOMATION TOOL")
    print("----------------------------------")

    filename = input("Enter input file name (example: input.txt): ")

    emails = extract_emails(filename)

    if emails:
        with open("emails_found.txt", "w") as file:
            for e in emails:
                file.write(e + "\n")

        print("\n Extraction Successful!")
        print(f" Total Emails Found: {len(emails)}")
        print(" Output saved in: emails_found.txt\n")

        print("Extracted Emails:")
        for e in emails:
            print(" -", e)
    else:
        print("\n No emails extracted.")

if __name__ == "__main__":
    main()
