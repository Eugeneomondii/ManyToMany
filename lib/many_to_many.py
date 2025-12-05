class Author:
    def __init__(self, name):
        self.name = name

    def contracts(self):
        """Return this author's contracts."""
        return [contract for contract in Contract.all if contract.author == self]

    def books(self):
        """Return this author's books."""
        return [contract.book for contract in self.contracts()]

    def sign_contract(self, book, date, royalties):
        """Create and return a new Contract."""
        return Contract(self, book, date, royalties)

    def total_royalties(self):
        """Return total royalties across all contracts."""
        return sum(contract.royalties for contract in self.contracts())


class Book:
    def __init__(self, title):
        self.title = title

    def contracts(self):
        """Return this book's contracts."""
        return [contract for contract in Contract.all if contract.book == self]

    def authors(self):
        """Return all authors with contracts for this book."""
        return [contract.author for contract in self.contracts()]


class Contract:
    all = []

    def __init__(self, author, book, date, royalties):
        if not isinstance(author, Author):
            raise Exception("author must be Author")
        if not isinstance(book, Book):
            raise Exception("book must be Book")
        if not isinstance(date, str):
            raise Exception("date must be str")
        if not isinstance(royalties, int):
            raise Exception("royalties must be int")

        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties

        Contract.all.append(self)

    @classmethod
    def contracts_by_date(cls, date):
        """Return all contracts matching date, in the order they appear."""
        return [contract for contract in cls.all if contract.date == date]
