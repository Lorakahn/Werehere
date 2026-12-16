"""Downtown Cinema - Movie Theater Booking System (console app).

Manages movies/showtimes, search, ticket booking, snack orders, checkout
with an itemized receipt, customer history and a popularity report.
All data is kept in memory only; nothing is read from or written to disk.
"""

from functools import reduce

# Fee policy: each step multiplies the RUNNING total, applied in order.
FEE_STEPS = (
    ("Service fee", 0.05),   # 5% service fee
    ("Booking fee", 0.02),   # then 2% booking fee
    ("City tax", 0.01),      # finally 1% city tax
)

# --- Seed data (in-memory only, no persistence) --------------------------

MOVIES = {
    "M1": {
        "title": "Galaxy Quest 2",
        "genres": ["Action", "Comedy", "Sci-Fi"],
        "showtimes": [
            {"start": "19:30", "price": 12.50, "total_seats": 40, "seats_available": 40},
            {"start": "22:00", "price": 14.00, "total_seats": 40, "seats_available": 38},
        ],
    },
    "M2": {
        "title": "The Last Horizon",
        "genres": ["Drama", "Sci-Fi"],
        "showtimes": [
            {"start": "18:00", "price": 9.50, "total_seats": 60, "seats_available": 42},
            {"start": "20:30", "price": 11.00, "total_seats": 60, "seats_available": 17},
        ],
    },
    "M3": {
        "title": "Laugh Factory Live",
        "genres": ["Comedy"],
        "showtimes": [
            {"start": "21:00", "price": 8.00, "total_seats": 80, "seats_available": 5},
        ],
    },
    "M4": {
        "title": "Midnight Heist",
        "genres": ["Action", "Thriller"],
        "showtimes": [
            {"start": "19:00", "price": 13.50, "total_seats": 50, "seats_available": 2},
            {"start": "21:45", "price": 12.00, "total_seats": 50, "seats_available": 50},
        ],
    },
}

CUSTOMERS = {
    "alex": {"name": "Alex", "orders": []},
    "maria": {"name": "Maria", "orders": []},
    "sam": {"name": "Sam", "orders": []},
}

SNACK_MENU = (
    ("Nachos", 6.50),
    ("Popcorn (Large)", 8.00),
    ("Soda", 3.50),
    ("Candy Apple", 4.75),
    ("Hot Dog", 5.25),
)

# Every distinct genre across all movies, as a set (no duplicates by design).
GENRE_SET = {genre for movie in MOVIES.values() for genre in movie["genres"]}
# End of chunk 1

# --- Display and search ---------------------------------------------------

def format_showtime(idx, show):
    """Return one fixed-width line describing a single showing."""
    return f"  [{idx}] {show['start']} - ${show['price']:.2f} (seats left: {show['seats_available']}/{show['total_seats']})"


def list_movies():
    """List all movies and their showtimes with numbered options.

    Uses lambda + map() to render the showing lines.
    """
    for mid, movie in MOVIES.items():
        print(f"\n{mid}: {movie['title']} [{', '.join(movie['genres'])}]")
        pairs = enumerate(movie["showtimes"], start=1)
        rendered = map(lambda pair: format_showtime(pair[0], pair[1]), pairs)
        for line in rendered:
            print(line)


def search_movies(genre=None, max_price=None):
    """Return movie ids matching optional genre and/or max ticket price.

    Uses filter() over the movie dict and lambda predicates. Unknown genres
    simply yield no results (never crash).
    """
    candidates = MOVIES.items()

    if genre is not None:
        needle = genre.strip().lower()
        # Set membership keeps unknown genres cheap and crash-free.
        known = {g.lower() for g in GENRE_SET}
        if needle not in known:
            return []
        candidates = filter(lambda item: needle in [g.lower() for g in item[1]["genres"]], candidates)

    if max_price is not None:
        candidates = filter(
            lambda item: any(s["price"] <= max_price for s in item[1]["showtimes"]),
            candidates,
        )

    return [mid for mid, _ in list(candidates)]


def show_search_results(results):
    """Print matching movies or a 'no results' message."""
    if not results:
        print("\nNo results found.")
        return
    print(f"\nFound {len(results)} movie(s):")
    for mid in sorted(results, key=lambda m: MOVIES[m]["title"]):
        movie = MOVIES[mid]
        cheapest = min(show["price"] for show in movie["showtimes"])
        print(f"  {mid}: {movie['title']} [{', '.join(movie['genres'])}] - tickets from ${cheapest:.2f}")


# End of chunk 2

# --- Booking and snacks ----------------------------------------------------

BOOKING = {
    "customer_id": None,
    "movie_id": None,
    "show_index": None,   # 0-based index into the movie's showtimes list
    "tickets": 0,
    "snacks": [],         # list of {"name", "price", "qty"} dicts
}


def ask_int(prompt):
    """Read an integer from input; return None when it is not a number."""
    raw = input(prompt).strip()
    try:
        return int(raw)
    except ValueError:
        return None


def choose_customer():
    """Ask for the customer id and store it. Membership is checked at checkout."""
    cid = input("Customer ID (alex / maria / sam): ").strip().lower()
    BOOKING["customer_id"] = cid or None
    if not cid:
        print("No customer selected.")


def select_showing():
    """Pick a movie and showing, then set the active booking to it."""
    list_movies()
    mid = input("\nMovie ID (or blank to cancel): ").strip().upper()
    if not mid:
        print("Booking cancelled.")
        return False
    if mid not in MOVIES:
        print(f"Unknown movie '{mid}'.")
        return False

    movie = MOVIES[mid]
    for idx, show in enumerate(movie["showtimes"], start=1):
        print(format_showtime(idx, show))
    choice = ask_int("Showing number: ")
    if choice is None or not 1 <= choice <= len(movie["showtimes"]):
        print("Invalid showing selection.")
        return False

    BOOKING["movie_id"] = mid
    BOOKING["show_index"] = choice - 1
    return True


def enter_tickets():
    """Ask how many tickets, refusing any overbooking for that showing."""
    if BOOKING["movie_id"] is None:
        print("No movie selected yet.")
        return False

    show = MOVIES[BOOKING["movie_id"]]["showtimes"][BOOKING["show_index"]]
    remaining = show["seats_available"]
    count = ask_int(f"How many tickets? ({remaining} seats left): ")
    if count is None or count <= 0:
        print("Invalid ticket count.")
        return False
    if count > remaining:
        print(f"Only {remaining} seat(s) left - booking refused.")
        return False

    BOOKING["tickets"] = count
    title = MOVIES[BOOKING["movie_id"]]["title"]
    print(f"{count} ticket(s) reserved for '{title}' at {show['start']}.")
    return True


def order_snacks():
    """Add snacks to the booking; a blank line finishes ordering."""
    if BOOKING["customer_id"] is None:
        print("Select a customer first (option 3).")
        return

    for i, (name, price) in enumerate(SNACK_MENU, start=1):
        print(f"  [{i}] {name} - ${price:.2f}")

    while True:
        raw = input("\nSnack number (blank to finish): ").strip()
        if not raw:
            break
        try:
            pick = int(raw)
        except ValueError:
            print("Enter a snack number from the list.")
            continue
        if not 1 <= pick <= len(SNACK_MENU):
            print("No such snack.")
            continue

        name, price = SNACK_MENU[pick - 1]
        qty = ask_int(f"Quantity for {name}: ") or 0
        if qty > 0:
            BOOKING["snacks"].append({"name": name, "price": price, "qty": qty})
            print(f"Added {qty} x {name}.")


def snack_subtotal():
    """Sum the cost of all snacks in the booking."""
    return sum(item["price"] * item["qty"] for item in BOOKING["snacks"])


# End of chunk 3a

# --- Fees and checkout ------------------------------------------------------

def apply_fees(total, steps=FEE_STEPS):
    """Recursively apply each fee step to the RUNNING total.

    Returns a list of (label, amount_after) pairs, in policy order;
    the last entry holds the final price. Recursion: one step per call.
    """
    if not steps:
        return []
    label, rate = steps[0]
    next_total = total * (1 + rate)
    return [(label, next_total)] + apply_fees(next_total, steps[1:])


def booking_subtotal():
    """Cost of tickets plus snacks for the current booking."""
    show = MOVIES[BOOKING["movie_id"]]["showtimes"][BOOKING["show_index"]]
    return show["price"] * BOOKING["tickets"] + snack_subtotal()


def find_booking_error():
    """Return a short error message when checkout cannot proceed, else None.

    Checks: customer selected and known? movie selected with tickets?
    still enough seats left?
    """
    cid = BOOKING["customer_id"]
    if not cid:
        return "No customer selected - start a booking (option 3) first."
    if cid not in CUSTOMERS:
        return f"Unknown customer '{cid}'."

    mid = BOOKING["movie_id"]
    if mid is None or mid not in MOVIES:
        return "No movie selected for checkout."
    if BOOKING["tickets"] < 1:
        return "No tickets reserved - complete the booking flow first (option 3)."
    show = MOVIES[mid]["showtimes"][BOOKING["show_index"]]
    if BOOKING["tickets"] > show["seats_available"]:
        return f"Overbooked - only {show['seats_available']} seat(s) left."
    return None


def finalize_booking():
    """Apply side effects once checkout succeeds: seats down, history up."""
    mid = BOOKING["movie_id"]
    show = MOVIES[mid]["showtimes"][BOOKING["show_index"]]
    show["seats_available"] -= BOOKING["tickets"]

    subtotal = booking_subtotal()
    fee_steps = apply_fees(subtotal)
    total = fee_steps[-1][1] if fee_steps else subtotal

    order = {
        "customer_id": BOOKING["customer_id"],
        "movie_id": mid,
        "title": MOVIES[mid]["title"],
        "show_start": show["start"],
        "tickets": BOOKING["tickets"],
        "ticket_price": show["price"],
        "snacks": list(BOOKING["snacks"]),
        "subtotal": subtotal,
        "fee_steps": fee_steps,
        "total": total,
    }
    CUSTOMERS[BOOKING["customer_id"]]["orders"].append(order)
    return order


def clear_booking():
    """Reset the shared booking state so a new one can start clean."""
    BOOKING["movie_id"] = None
    BOOKING["show_index"] = None
    BOOKING["tickets"] = 0
    BOOKING["snacks"] = []


def receipt_row(label, amount):
    """Build one fixed-width receipt row: label left, dollar amount right."""
    return f"  {label:<40}${amount:>7.2f}"


def format_receipt(order):
    """Return a fixed-width itemized receipt for one completed order."""
    width = 50
    lines = [
        "=" * width,
        "DOWNTOWN CINEMA".center(width),
        "BOOKING RECEIPT".center(width),
        "=" * width,
        f"Customer: {CUSTOMERS[order['customer_id']]['name']}",
        f"Movie: {order['title']} ({order['show_start']})",
        "-" * width,
    ]

    lines.append(receipt_row(
        f"{order['tickets']} x Ticket @ ${order['ticket_price']:.2f}",
        order["tickets"] * order["ticket_price"],
    ))
    for item in order["snacks"]:
        lines.append(receipt_row(
            f"{item['qty']} x {item['name']} @ ${item['price']:.2f}",
            item["price"] * item["qty"],
        ))

    lines.append("-" * width)
    lines.append(receipt_row("Subtotal", order["subtotal"]))

    running = order["subtotal"]
    for label, after in order["fee_steps"]:
        lines.append(receipt_row(label, after - running))
        running = after

    lines.append(receipt_row("TOTAL DUE", order["total"]))
    lines.append("=" * width)
    return "\n".join(lines)


def checkout():
    """Validate the current booking, finalize it, and print the receipt."""
    error = find_booking_error()
    if error:
        print(error)
        return

    order = finalize_booking()
    clear_booking()
    print(format_receipt(order))
    print("Payment received - enjoy the show!")

# --- History and reports ----------------------------------------------------

def all_orders():
    """Every order placed across all customers."""
    return [order for customer in CUSTOMERS.values() for order in customer["orders"]]


def show_customer_history(cid):
    """Print every past order for one known customer, or a clear message."""
    if cid not in CUSTOMERS:
        print(f"Unknown customer '{cid}'.")
        return

    orders = CUSTOMERS[cid]["orders"]
    print(f"\nHistory for {CUSTOMERS[cid]['name']}:")
    if not orders:
        print("  No past bookings.")
        return

    for i, order in enumerate(orders, start=1):
        snacks = ", ".join(f"{item['qty']}x {item['name']}" for item in order["snacks"]) or "none"
        print(f"  [{i}] {order['title']} @ {order['show_start']}")
        print(f"      tickets: {order['tickets']} | snacks: {snacks}")
        print(f"      subtotal ${order['subtotal']:.2f} -> total paid ${order['total']:.2f}")


def popularity_report():
    """Rank movies by tickets sold; overall revenue summed via reduce()."""
    counts = {}
    for order in all_orders():
        counts[order["movie_id"]] = counts.get(order["movie_id"], 0) + order["tickets"]

    if not counts:
        print("\nNo sales recorded yet.")
        return

    ranked = sorted(MOVIES.items(), key=lambda item: -counts.get(item[0], 0))
    revenue = reduce(lambda acc, order: acc + order["total"], all_orders(), 0.0)

    print("\nPopularity report (ranked by tickets sold):")
    for rank, (mid, movie) in enumerate(ranked, start=1):
        print(f"  {rank}. {movie['title']} - {counts.get(mid, 0)} ticket(s)")
    print(f"\n  Total revenue after fees: ${revenue:.2f}")

# --- Menu ---------------------------------------------------------------------

MENU_OPTIONS = {
    "1": "List all movies and showtimes",
    "2": "Search by genre and/or max ticket price",
    "3": "Start a booking (customer + movie + tickets)",
    "4": "Order snacks for the current booking",
    "5": "Checkout - print an itemized receipt",
    "6": "Show one customer's history",
    "7": "Popularity report (tickets sold per movie)",
    "8": "Exit",
}


def show_menu():
    """Print the main menu."""
    print("\n" + "=" * 40)
    print("DOWNTOWN CINEMA - BOOKING SYSTEM".center(40))
    print("=" * 40)
    for key in MENU_OPTIONS:
        print(f" [{key}] {MENU_OPTIONS[key]}")


def current_booking_summary():
    """Print what the active booking currently contains."""
    if BOOKING["movie_id"] is None:
        print("Current booking: no movie selected yet.")
        return
    show = MOVIES[BOOKING["movie_id"]]["showtimes"][BOOKING["show_index"]]
    cid = BOOKING["customer_id"] or "none"
    print(
        f"Current booking: customer '{cid}', "
        f"{MOVIES[BOOKING['movie_id']]['title']} @ {show['start']}, "
        f"{BOOKING['tickets']} ticket(s), snacks ${snack_subtotal():.2f}"
    )


def run_search():
    """Ask for optional genre and/or max price, then show matches."""
    genre = input("Genre (blank to skip): ").strip() or None
    raw = input("Max ticket price (blank to skip): ").strip()
    max_price = None
    if raw:
        try:
            max_price = float(raw)
        except ValueError:
            print("Price not a number - ignoring it.")
    show_search_results(search_movies(genre, max_price))


def run_booking():
    """Ask for customer, movie and showing, then ticket count."""
    choose_customer()
    if select_showing() and enter_tickets():
        current_booking_summary()


def main_menu_loop():
    """Dispatch menu choices until the user exits; bad input is never fatal."""
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            list_movies()
        elif choice == "2":
            run_search()
        elif choice == "3":
            run_booking()
        elif choice == "4":
            order_snacks()
            current_booking_summary()
        elif choice == "5":
            checkout()
        elif choice == "6":
            cid = input("Customer ID (alex / maria / sam): ").strip().lower() or None
            if cid:
                show_customer_history(cid)
            else:
                print("No customer selected.")
        elif choice == "7":
            popularity_report()
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid option - enter 1-8.")


def main():
    """Program entry point."""
    try:
        main_menu_loop()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")


if __name__ == "__main__":
    main()

# End of file