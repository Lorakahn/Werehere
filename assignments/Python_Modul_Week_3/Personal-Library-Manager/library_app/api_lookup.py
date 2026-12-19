import requests

def lookup_book(title):
    try:
        response = requests.get(
            "https://openlibrary.org/search.json",
            params={
                "title": title,
                "fields": "title,author_name,first_publish_year,subject",
                "limit": 1
            },
            timeout=5
        )
        response.raise_for_status()
        data = response.json()
        results = data.get("docs") if isinstance(data, dict) else None

        if not isinstance(results, list) or not results:
            print("Book not found.")
            return None

        result = results[0]
        if not isinstance(result, dict):
            print("Book information is incomplete.")
            return None

        authors = result.get("author_name") or []
        year = result.get("first_publish_year")
        subjects = result.get("subject") or []

        if (
            not isinstance(result.get("title"), str)
            or not result["title"].strip()
            or not isinstance(authors, list)
            or not authors
            or not all(isinstance(author, str) and author.strip() for author in authors)
            or type(year) is not int
        ):
            print("Book information is incomplete.")
            return None

        book = {
            "title": result["title"],
            "author": ", ".join(authors),
            "year": year,
            "genre": subjects[0] if isinstance(subjects, list) and subjects else "Unknown"
        }
        return book

    except requests.exceptions.Timeout:
        print("The request timed out.")
        return None

    except requests.exceptions.ConnectionError:
        print("Could not connect to Open Library.")
        return None

    except requests.exceptions.RequestException:
        print("An error occurred while looking up the book.")
        return None
