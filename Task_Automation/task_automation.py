"""
Task Automation with Python
===========================
Automates three small, repetitive tasks:

  1. Move all .jpg files from one folder into a new folder   (os, shutil)
  2. Extract all email addresses from a .txt file and save   (re, file handling)
  3. Scrape the <title> of a fixed webpage and save it       (requests, re, file handling)

Run in VS Code:  open this file and press the "Run Python File" button,
or type in the terminal:  python task_automation.py

Only the third task needs a third-party package:  pip install requests
"""

import html
import os
import re
import shutil

# All files are created next to this script, no matter where you run it from.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---- Settings (change these if you like) ----------------------------------
SOURCE_FOLDER = os.path.join(BASE_DIR, "source_images")   # where the pictures are now
JPG_FOLDER = os.path.join(BASE_DIR, "jpg_files")          # where .jpg files will be moved
EMAIL_INPUT_FILE = os.path.join(BASE_DIR, "sample_text.txt")
EMAIL_OUTPUT_FILE = os.path.join(BASE_DIR, "emails_found.txt")
TITLE_URL = "https://example.com"                          # the fixed webpage
TITLE_OUTPUT_FILE = os.path.join(BASE_DIR, "page_title.txt")
# ---------------------------------------------------------------------------


# =========================================================================
# Task 1: Move all .jpg files into a new folder
# =========================================================================
def unique_destination(folder, filename):
    """Return a path inside `folder` that does not overwrite an existing file."""
    name, ext = os.path.splitext(filename)
    candidate = os.path.join(folder, filename)
    counter = 1
    while os.path.exists(candidate):
        candidate = os.path.join(folder, f"{name}_{counter}{ext}")
        counter += 1
    return candidate


def move_jpg_files(source_folder=SOURCE_FOLDER, target_folder=JPG_FOLDER):
    """Move every .jpg / .jpeg file (any letter case) from source to target."""
    if not os.path.isdir(source_folder):
        print(f"[!] Source folder not found: {source_folder}")
        print("    Tip: choose option 4 to create demo files first.")
        return 0

    os.makedirs(target_folder, exist_ok=True)

    moved = 0
    for filename in os.listdir(source_folder):
        full_path = os.path.join(source_folder, filename)
        if os.path.isfile(full_path) and filename.lower().endswith((".jpg", ".jpeg")):
            destination = unique_destination(target_folder, filename)
            shutil.move(full_path, destination)
            print(f"    Moved: {filename}  ->  {os.path.basename(destination)}")
            moved += 1

    if moved == 0:
        print("    No .jpg files found.")
    else:
        print(f"[OK] Moved {moved} file(s) to: {target_folder}")
    return moved


# =========================================================================
# Task 2: Extract email addresses from a .txt file
# =========================================================================
EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def extract_emails(input_file=EMAIL_INPUT_FILE, output_file=EMAIL_OUTPUT_FILE):
    """Find all unique email addresses in input_file and save them to output_file."""
    if not os.path.isfile(input_file):
        print(f"[!] Input file not found: {input_file}")
        print("    Tip: choose option 4 to create demo files first.")
        return []

    with open(input_file, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()

    found = EMAIL_PATTERN.findall(text)

    # Remove duplicates (case-insensitive) while keeping the original order.
    seen = set()
    unique_emails = []
    for email in found:
        key = email.lower()
        if key not in seen:
            seen.add(key)
            unique_emails.append(email)

    with open(output_file, "w", encoding="utf-8") as f:
        for email in unique_emails:
            f.write(email + "\n")

    if unique_emails:
        for email in unique_emails:
            print(f"    {email}")
        print(f"[OK] Saved {len(unique_emails)} unique email(s) to: {output_file}")
    else:
        print("    No email addresses found.")
    return unique_emails


# =========================================================================
# Task 3: Scrape the title of a fixed webpage
# =========================================================================
def scrape_title(url=TITLE_URL, output_file=TITLE_OUTPUT_FILE):
    """Download a page, read its <title>, and save it to output_file."""
    try:
        import requests
    except ImportError:
        print("[!] The 'requests' package is not installed.")
        print("    Install it with:  pip install requests")
        return None

    headers = {"User-Agent": "Mozilla/5.0 (Task Automation Script)"}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # raises an error for 404, 500, etc.
    except requests.exceptions.RequestException as error:
        print(f"[!] Could not fetch {url}")
        print(f"    Reason: {error}")
        return None

    match = re.search(r"<title[^>]*>(.*?)</title>", response.text,
                      re.IGNORECASE | re.DOTALL)
    if not match:
        print("[!] No <title> tag found on that page.")
        return None

    # Tidy up: decode things like &amp; and collapse extra whitespace.
    title = " ".join(html.unescape(match.group(1)).split())

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"URL: {url}\n")
        f.write(f"Title: {title}\n")

    print(f"    Title: {title}")
    print(f"[OK] Saved to: {output_file}")
    return title


# =========================================================================
# Demo data so you can test everything immediately
# =========================================================================
def create_demo_files():
    """Create sample .jpg files and a sample text file (never overwrites real data)."""
    os.makedirs(SOURCE_FOLDER, exist_ok=True)
    for name in ["holiday.jpg", "family.JPG", "profile.jpeg", "notes.txt", "logo.png"]:
        path = os.path.join(SOURCE_FOLDER, name)
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write("demo file")

    if not os.path.exists(EMAIL_INPUT_FILE):
        sample = (
            "Hello team,\n"
            "Please contact john.doe@example.com or jane_smith99@company.co.in.\n"
            "Support: support@my-site.org. Duplicate: JOHN.DOE@example.com\n"
            "This is not an email: hello@ or @nothing.\n"
        )
        with open(EMAIL_INPUT_FILE, "w", encoding="utf-8") as f:
            f.write(sample)

    print("[OK] Demo files created:")
    print(f"    {SOURCE_FOLDER}")
    print(f"    {EMAIL_INPUT_FILE}")


# =========================================================================
# Menu
# =========================================================================
def main():
    while True:
        print("\n==== Task Automation Menu ====")
        print("1. Move all .jpg files to a new folder")
        print("2. Extract email addresses from a .txt file")
        print("3. Scrape the title of a webpage")
        print("4. Create demo files for testing")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            move_jpg_files()
        elif choice == "2":
            extract_emails()
        elif choice == "3":
            scrape_title()
        elif choice == "4":
            create_demo_files()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("[!] Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
