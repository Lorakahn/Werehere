Data Types

Movies (id, title, genre, showtimes, ticket_price, available_seats, popularity)

customers(id, name, orders)

Snacks (name, price)\
fees(type, amount)

Functions

addMovie(title, genre, showtimes, ticket_price)

searchByGenre(genre)

searchByPrice(price)

SearchByAvailability(seats)

bookTicket(movie_id, showtime, seat_count)

snackBarOrders(orders)

calcFees(order_price)(incursive)

checkout(movie_id, showtime, seat_count, orders)

printReciept(movie_id, showtime, seat_count, orders)

printCustomerHistory(customer_id)

popularityReport(movies_popularity)