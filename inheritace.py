from abc import ABC, abstractmethod


class LibraryItem(ABC):                     # CLASS (abstract base for inheritance)
    """Anything the library lends out."""

    loan_days = 14                          # class attribute: shared default

    def __init__(self, title, year):
        self.title = title                  # public: no rules, so no protection needed
        self.year = year                    # goes through the validated property below
        self._checked_out = False           # ENCAPSULATION: internal, change via methods only

    # ---- ENCAPSULATION: validated property ----
    @property
    def year(self):
        return self._year

    @year.setter
    def year(self, value):
        if not isinstance(value, int) or value < 1450:
            raise ValueError(f"Invalid year: {value!r}")
        self._year = value

    # ---- ENCAPSULATION: read-only property ----
    @property
    def is_available(self):
        return not self._checked_out

    # ---- METHODS: instance methods that change state and guard the rules ----
    def check_out(self):
        if self._checked_out:
            raise RuntimeError(f"{self.title} is already checked out")
        self._checked_out = True
        return self.loan_days

    def return_item(self):
        self._checked_out = False

    # ---- INHERITANCE: every subclass must provide this ----
    @abstractmethod
    def late_fee(self, days_late):
        ...

    # ---- METHODS: dunder methods ----
    def __repr__(self):
        return f"{type(self).__name__}({self.title!r}, {self.year})"

    def __lt__(self, other):                # makes sorted() work (by year)
        return self.year < other.year


class Book(LibraryItem):                    # INHERITANCE: a Book *is a* LibraryItem
    def __init__(self, title, year, pages):
        super().__init__(title, year)       # let the parent do its setup first
        self.pages = pages                  # then add Book-specific data

    def late_fee(self, days_late):          # fulfils the abstract method
        return 0.25 * days_late

    @classmethod                            # METHODS: alternative constructor
    def from_csv_row(cls, row):
        title, year, pages = row.split(",")
        return cls(title.strip(), int(year), int(pages))


class DVD(LibraryItem):
    loan_days = 7                           # INHERITANCE: overrides the class attribute

    def __init__(self, title, year, minutes):
        super().__init__(title, year)
        self.minutes = minutes

    def late_fee(self, days_late):          # different rule than Book's
        return min(1.00 * days_late, 10.00)

    @staticmethod                           # METHODS: related helper, needs no self/cls
    def format_runtime(minutes):
        return f"{minutes // 60}h {minutes % 60}m"
