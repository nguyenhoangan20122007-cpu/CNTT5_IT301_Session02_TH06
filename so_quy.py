import sys
import timeit
from heapq import nlargest

OPENING = 2000000
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    """Có sẵn. Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    """Có sẵn. Sổ quỹ giả lập n giao dịch dùng để đo hiệu năng."""
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    """Có sẵn. 3150000 -> "3.150.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    return totals(book)[2]


def transactions_with_balances(book):
    current_balance = OPENING
    for transaction in book:
        _, kind, amount = transaction
        current_balance += amount if kind == "THU" else -amount
        yield transaction, current_balance


def running_balances(book):
    return [current_balance for _, current_balance in transactions_with_balances(book)]


def next_code(book):
    return f"GD{len(book) + 1:03d}"


def add_tx(book, kind_text, amount_text):
    kind = kind_text.strip().upper()
    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")
    try:
        amount = int(amount_text)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên dương") from None
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    if kind == "CHI":
        current_balance = balance(book)
        if amount > current_balance:
            raise ValueError(f"Không đủ tiền trong quỹ: số dư {money(current_balance)}")
    transaction = [next_code(book), kind, amount]
    book.append(transaction)
    return transaction


def totals(book):
    income = 0
    expenses = 0
    for _, kind, amount in book:
        if kind == "THU":
            income += amount
        else:
            expenses += amount
    return income, expenses, OPENING + income - expenses


def top_expenses(book, k):
    expenses = (transaction for transaction in book if transaction[1] == "CHI")
    return nlargest(k, expenses, key=lambda transaction: transaction[2])


def benchmark(sizes, number=10):
    rows = []
    for size in sizes:
        book = make_big_book(size)
        elapsed = timeit.timeit(lambda: balance(book), number=number)
        rows.append((size, elapsed * 1000 / number, sys.getsizeof(book)))
    return rows
