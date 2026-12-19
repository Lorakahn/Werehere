# `unittest` examples from this project

`test_api_lookup.py` already shows how to replace a dependency with `@patch`, control it with `return_value` or `side_effect`, and check a result with `assertEqual` or `assertIsNone`. The other test files use those same ideas with terminal input, terminal output, and files.

## Check a `print()` call with `assert_called_once_with()`

In `test_book_operations.py`, an empty library should display one message:

```python
@patch("builtins.print")
def test_view_empty_library(self, mock_print):
    view_books([])
    mock_print.assert_called_once_with("Book list is empty.")
```

1. `@patch("builtins.print")` temporarily replaces the real `print` with a mock, so nothing is printed to the terminal.
2. `view_books([])` runs and calls the mock.
3. `mock_print.assert_called_once_with(...)` checks **both** that `print` was called exactly once and that its arguments matched.

This assertion belongs to the mock (`mock_print`), so you don't write `self.assert_called_once_with(...)`. It checks the arguments passed to `print`, not the text that `print` would write. For example, if the code calls `print("Hello", end="!")`, the matching assertion is `mock_print.assert_called_once_with("Hello", end="!")`.

Other useful checks on a mock:

| Check | What it verifies |
| --- | --- |
| `mock_print.assert_called_once()` | It was called exactly once, with any arguments. |
| `mock_print.assert_called_with("Hello")` | Its most recent call used `"Hello"`. Earlier calls are allowed. |
| `mock_print.assert_any_call("Hello")` | At least one call used `"Hello"`. |
| `mock_print.assert_not_called()` | It was never called. |

## Replace `input()` and combine patches

```python
@patch("builtins.print")
@patch("builtins.input", return_value="1984")
def test_search_no_match(self, mock_input, mock_print):
    books = [{"title": "Dune", "author": "Frank Herbert"}]
    search_books(books)
    mock_print.assert_called_once_with("No books found matching '1984'.")
```

`return_value` supplies the answer without waiting for someone to type. For several prompts, use `side_effect=["Dune", "Frank Herbert", "1965", "Science Fiction"]` to return one answer per call. With stacked patches, the bottom decorator supplies the first mock argument after `self`, so `mock_input` comes before `mock_print`.

## Check text in output with `assertIn()`

When a function prints a table in several calls, checking every `print()` call would tie the test to the table's formatting. You can capture the combined output with `StringIO`:

```python
from io import StringIO

with patch("sys.stdout", new_callable=StringIO) as output:
    view_books([self.book])

self.assertIn("Dune", output.getvalue())
```

`new_callable=StringIO` replaces standard output with an in-memory text stream. `getvalue()` returns the captured text, and `assertIn(expected, actual)` checks that it contains the expected string. The search tests use the same assertion on `mock_print.call_args.args[0]`, the first positional argument of the most recent `print()` call.

## Test real files in a temporary directory

In `test_file_handler.py`, `setUp()` runs before each test. It gives each test its own directory, and `addCleanup()` registers cleanup even if the test fails:

```python
def setUp(self):
    folder = TemporaryDirectory()
    self.addCleanup(folder.cleanup)
    self.folder = Path(folder.name)
```

The tests use `Path.write_text()` to prepare input files and `Path.read_text()` to inspect output files. This lets you verify actual JSON and CSV behavior without touching `data/library.json`.

## Check a false condition or an exception

```python
# Loading a missing library doesn't create the file.
load_library(path)
self.assertFalse(path.exists())
```

```python
# Strict mode raises an error when the JSON contains an object instead of a list.
path.write_text("{}", encoding="utf-8")
with self.assertRaises(ValueError):
    load_library(path, strict=True)
```

`assertFalse()` checks that a condition is false. `assertRaises()` checks that the code inside the `with` block raises the specified exception. If no exception is raised, the test fails.

## Mark a known failure with `expectedFailure`

The successful add test originally used `@unittest.expectedFailure` while `add_book()` had a known bug. The test still described what should work. If a test marked this way starts passing, `unittest` reports an **unexpected success**. Once `add_book()` was fixed, the decorator was removed so the test runs as a normal passing test.
