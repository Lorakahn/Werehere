# Personal Library Manager

A Python terminal app for managing a book collection. Add, view, search, or delete books; exchange records using CSV; or look up book details through Open Library. The collection is saved to a JSON file so it survives when the program exits.

The main file I/O lesson is the difference between **data in memory** and **data on disk**. Adding a dictionary to a Python list changes the list for the current run. Writing that list to a file makes the change available the next time you start the program.

## Run the app

Install Python 3, then open a terminal in this `Personal-Library-Manager` folder and run:

```shell
python -m pip install -r requirements.txt
python main.py
```

If Windows recognizes `py` instead of `python`, use `py` in both commands. The dependency `requests` is imported when the app starts. An internet connection is only needed when you choose an Open Library lookup.

| Option | What it does |
| --- | --- |
| 1. Add a book | Enter a title, author, publication year, and genre. You can look up the author and year online or enter them manually. |
| 2. View all books | Display the collection currently loaded into memory. |
| 3. Search books | Find a partial match in the title or author, ignoring capitalization. |
| 4. Delete a book | Enter the full title. The app removes the first matching book, ignoring capitalization. |
| 5. Export library to CSV | Write the current collection to `data/library.csv`, replacing any previous contents. |
| 6. Import books from CSV | Read `data/library.csv`, append valid records from the file, and save the updated collection to JSON. |
| 7. Search using Open Library | Display book details from Open Library without adding the book to your collection. |
| 8. Exit | Close the app. Each successful add, delete, or import is saved immediately. |

## Where the files live

| File | Role |
| --- | --- |
| [`main.py`](main.py) | Builds the paths, loads the collection, runs the menu, and decides when to save. |
| [`library_app/file_handler.py`](library_app/file_handler.py) | Validates book records and reads and writes JSON and CSV files. |
| [`library_app/book_operations.py`](library_app/book_operations.py) | Works with the in-memory list: adds, displays, searches, and deletes books. |
| [`library_app/api_lookup.py`](library_app/api_lookup.py) | Requests book details from Open Library. |
| `data/library.json` | The saved collection. The app creates it with an empty list (`[]`) if it is missing at startup. |
| `data/library.csv` | The file used for both export and import. Export creates it; you can also supply your own. |

`main.py` uses `os.path.abspath(__file__)` and `os.path.dirname()` to get the folder that contains the script. It then uses `os.path.join()` to build the paths to the data files. This is why the app looks for `data` beside `main.py` even if you launch the script from another working directory. Before writing, `os.makedirs(..., exist_ok=True)` creates the destination folder if necessary.

## JSON: saving the collection between runs

In Python, the collection is a list of dictionaries. Each dictionary represents one book. JSON stores the same structure as text: an array (`[...]`) containing one object (`{...}`) per book.

```json
[
    {
        "title": "Dune",
        "author": "Frank Herbert",
        "year": 1965,
        "genre": "Science Fiction"
    }
]
```

### Reading JSON

This is the read at the heart of `load_library()`:

```python
with open(filepath, "r", encoding="utf-8") as file:
    books = json.load(file)
```

- `open()` gives Python a file object. `"r"` opens an existing file for reading.
- `encoding="utf-8"` tells Python how to turn the file's bytes into text. Using the same encoding when reading and writing preserves characters such as `é` and `ü`.
- `with` closes the file when the block ends, even if an exception occurs. Once `json.load()` has read the file, the resulting list can still be used after the file closes.
- `json.load(file)` parses JSON from an open file. It can parse valid JSON that is unsuitable for this app, such as a single object instead of a list. The code checks the list and each book separately after parsing.

Each book must have `title`, `author`, `year`, and `genre`. The title must contain some non-whitespace text, the author and genre must be strings, and the year must be an integer. A year stored as text, such as `"1965"`, is converted to the integer `1965`. If an existing JSON file is malformed or fails validation, the app reports the error and stops at startup so it does not continue with an empty collection that could overwrite the existing file.

### Writing JSON

`json.dump(books, file)` is the opposite of `json.load(file)`: it turns Python values into JSON and writes the result to an open file. The project uses `indent=4` to make the output easier to read and `ensure_ascii=False` to keep characters such as `é` readable in the UTF-8 file.

The app writes JSON in two ways:

1. **First run:** `open(filepath, "x", encoding="utf-8")` creates the file exclusively. If it already exists, Python raises `FileExistsError`, so initialization cannot overwrite it.
2. **Later saves:** `save_library()` validates the books, writes them to a temporary file in the same folder, closes that file, and uses `os.replace()` to put it in place of `library.json`. A `finally` block cleans up the temporary file if it was created but not moved. Opening `library.json` directly in `"w"` mode would empty the existing file as soon as it opened; writing to a temporary file first keeps the previous JSON in place if writing the new file fails.

When you add, delete, or import books, `main.py` first prepares an updated list. It adopts that list in memory only after the save succeeds.

## CSV: exchanging books with other tools

CSV is a table in a text file. The first row contains the column names, and each later row represents one book. Save a file named `library.csv` in the `data` folder to use it with option 6:

```csv
title,author,year,genre
Dune,Frank Herbert,1965,Science Fiction
"The Lion, the Witch and the Wardrobe",C. S. Lewis,1950,Fantasy
```

The header must be exactly `title,author,year,genre`, in that order. The quotes around the second title tell the CSV reader that the commas inside the title belong to a single field. This is one reason the project uses the `csv` module instead of splitting each line on commas.

### Exporting rows

`export_to_csv()` opens the file with `"w"` mode and UTF-8 encoding. `"w"` creates the file if missing or truncates it if it already exists. `csv.DictWriter` uses the book keys to produce columns in the expected order. `writeheader()` writes the column names, even if there are no books, and `writerows()` writes one row per book.

### Importing rows

`import_from_csv()` opens the file in `"r"` mode with `encoding="utf-8-sig"`. This reads ordinary UTF-8 and also accepts the optional byte-order mark (BOM) that some editors add at the start of a UTF-8 file. Both import and export use `newline=""` so the `csv` module can handle line endings itself; this also avoids extra blank lines on Windows.

`csv.DictReader` uses the header as dictionary keys. CSV values arrive as strings, so the shared validation step converts a year like `"1965"` to an integer before the record is saved to JSON. The app checks the header and every row before adding anything. A missing file, a wrong header, or a malformed row results in no books being imported. If the file is valid, its books are **appended** to the collection. Import does not check for duplicates, so importing your own export back into the same collection will add another copy of each book.

## Try it: follow a book from the terminal to disk

1. Run `python main.py`. On a fresh start, open `data/library.json` in a text editor and look for `[]`.
2. Choose **1** to add `Dune`, press Enter to skip online lookup, and enter `Frank Herbert`, `1965`, and `Science Fiction`. Open or refresh `data/library.json` and compare it with the JSON example above.
3. Choose **8** to exit, then run `python main.py` again. Choose **2** and confirm the book is still there: the app read it from disk into a new Python list.
4. Choose **5** and inspect `data/library.csv`. Keep the header and replace the exported row with the `The Lion, the Witch and the Wardrobe` row from the CSV example. Save the CSV and choose **6**. Both titles should now appear in `data/library.json`.
5. To see what happens when validation fails, change `1950` in the CSV to `unknown` and choose **6** again. The app reports an invalid year, and the saved collection stays as it was.

## Run the tests

From the project folder:

```shell
python -m unittest discover -v
```

To focus on file operations:

```shell
python -m unittest tests.test_file_handler -v
```

[`tests/test_file_handler.py`](tests/test_file_handler.py) uses a temporary directory for each test, so it can write real files without touching your collection. Start with `test_save_library()` to see how a test reads back the JSON that the app wrote, or `test_import_rejects_invalid_csv()` to see how it tests bad input. The [unit testing guide](tests/UNITTEST_GUIDE.md) explains the test techniques used in this project.
