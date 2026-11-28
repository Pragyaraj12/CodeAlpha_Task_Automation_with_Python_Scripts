# Task Automation with Python

A beginner-friendly Python project that automates three small, repetitive tasks from one simple menu:

1. **Move all `.jpg` files** from one folder into a new folder
2. **Extract all email addresses** from a `.txt` file and save them to another file
3. **Scrape the title** of a fixed webpage and save it

## Concepts Used

| Concept | Where it is used |
|---|---|
| `os` | Building file paths, listing folders, creating directories |
| `shutil` | Moving image files between folders |
| `re` (regular expressions) | Finding email addresses and the page `<title>` |
| `requests` | Downloading a webpage |
| File handling | Reading and writing `.txt` files with `open()` |

## Features

- Simple menu-driven interface, so there is nothing to configure before running
- Works on Windows, macOS and Linux
- Matches `.jpg` and `.jpeg` in any letter case (`.JPG`, `.Jpg`, ...)
- Never overwrites files: duplicate names are renamed (`photo_1.jpg`)
- Removes duplicate emails, ignoring upper/lower case
- Handles network errors, timeouts and bad pages without crashing
- Built-in demo data so you can test everything immediately

## Requirements

- Python 3.7 or higher
- The `requests` library (only needed for the web scraping task)

```bash
pip install requests
```

## How to Run

1. Clone the repository or download the files:

   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. Run the script:

   ```bash
   python task_automation.py
   ```

   In VS Code you can also open `task_automation.py` and click the **Run Python File** button.

3. Choose option **4** first to create demo files, then try options 1, 2 and 3.

## Menu Options

```
==== Task Automation Menu ====
1. Move all .jpg files to a new folder
2. Extract email addresses from a .txt file
3. Scrape the title of a webpage
4. Create demo files for testing
5. Exit
```

### 1. Move `.jpg` files

Moves every `.jpg` / `.jpeg` file from `source_images/` into a new `jpg_files/` folder. Other file types are left untouched.

```
    Moved: holiday.jpg  ->  holiday.jpg
    Moved: profile.jpeg  ->  profile.jpeg
    Moved: family.JPG  ->  family.JPG
[OK] Moved 3 file(s) to: .../jpg_files
```

### 2. Extract email addresses

Reads `sample_text.txt`, finds all email addresses using a regular expression, removes duplicates and saves them to `emails_found.txt`.

```
    john.doe@example.com
    jane_smith99@company.co.in
    support@my-site.org
[OK] Saved 3 unique email(s) to: .../emails_found.txt
```

### 3. Scrape a webpage title

Fetches the page at `TITLE_URL` (default: `https://example.com`), extracts the `<title>` tag and saves it to `page_title.txt`.

```
    Title: Example Domain
[OK] Saved to: .../page_title.txt
```

Contents of `page_title.txt`:

```
URL: https://example.com
Title: Example Domain
```

## Project Structure

```
.
├── task_automation.py    # main script
├── README.md
│
│   Created when you run the script:
├── source_images/        # demo images (option 4)
├── jpg_files/            # destination for moved .jpg files (option 1)
├── sample_text.txt       # demo text with emails (option 4)
├── emails_found.txt      # output of option 2
└── page_title.txt        # output of option 3
```

## Customization

All settings are at the top of `task_automation.py`:

```python
SOURCE_FOLDER = os.path.join(BASE_DIR, "source_images")
JPG_FOLDER = os.path.join(BASE_DIR, "jpg_files")
EMAIL_INPUT_FILE = os.path.join(BASE_DIR, "sample_text.txt")
EMAIL_OUTPUT_FILE = os.path.join(BASE_DIR, "emails_found.txt")
TITLE_URL = "https://example.com"
TITLE_OUTPUT_FILE = os.path.join(BASE_DIR, "page_title.txt")
```

Change `SOURCE_FOLDER` to point at a real folder of photos, `EMAIL_INPUT_FILE` to your own text file, or `TITLE_URL` to any webpage you want.

> **Note:** Option 1 *moves* files (it does not copy them). Test it on the demo folder before pointing it at your real photos.

## How It Works

- **Moving files:** `os.listdir()` lists the folder, `str.endswith()` filters by extension, and `shutil.move()` relocates each file.
- **Extracting emails:** the regex `[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}` matches the common email format.
- **Scraping the title:** `requests.get()` downloads the HTML, then `re.search()` pulls out the text between `<title>` and `</title>`.

## Possible Improvements

- Accept the folder, file or URL from the user at runtime
- Add other image extensions (`.png`, `.gif`) or sort files into folders by type
- Scrape multiple URLs from a list
- Add a command-line interface with `argparse`

## License

This project is open source and free to use for learning purposes.
