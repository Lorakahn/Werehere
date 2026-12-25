from . import storage

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.users = []
    

    def add_book(self, book):
        if not book.book_id.strip():
            return False
        
        for b in self.books:
            if b.book_id.strip().casefold() == book.book_id.strip().casefold():
                return False
        
        self.books.append(book)
        return True
    

    def add_user(self, user):
        if not user.name.strip() or not user.password.strip():
            return False
    
        for u in self.users:
            if u.name.strip().casefold() == user.name.strip().casefold():
                return False 

        self.users.append(user)
        return True


    def get_book(self, book_id):
        for b in self.books:
            if b.book_id.strip().casefold() == book_id.strip().casefold():
                return b
        return None
        

    def get_user(self, name):
        for u in self.users:
            if u.name.strip().casefold() == name.strip().casefold():
                return u 
        return None
        

    def show_all_books(self):
        if not self.books:
            return "There are no books in the library."
        return "\n".join(b.show_info() for b in self.books)
        

    def login(self, name, password):
        u = self.get_user(name)

        if u and u.password == password:
            return u
        return None
        

    def save(self, file):
        storage.save_library(self, file)
        
    def load(self, file):
        storage.load_library(self, file)

    
