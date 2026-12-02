from so_quy import (
    add_tx,
    balance,
    benchmark,
    make_book,
    money,
    top_expenses,
    totals,
    transactions_with_balances,
)

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    code, kind, amount = tx
    return f"{code} | {kind} | {money(amount)}"


def view_menu(book):
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        for transaction, current_balance in transactions_with_balances(book):
            print(f"{format_tx(transaction)} | số dư {money(current_balance)}")
    elif choice == "2":
        try:
            count = int(input("Số giao dịch: "))
            if count <= 0:
                raise ValueError
        except ValueError:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        for position in range(1, min(count, len(book)) + 1):
            print(format_tx(book[-position]))
    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    kind = input("Loại (THU/CHI): ")
    amount = input("Số tiền (đồng): ")
    try:
        transaction = add_tx(book, kind, amount)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi {transaction[0]}. Số dư: {money(balance(book))}")


def report_menu(book):
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    choice = input("Chọn báo cáo: ").strip()
    if choice == "1":
        income, expenses, current_balance = totals(book)
        print(f"Tổng thu: {money(income)} | Tổng chi: {money(expenses)} | Số dư: {money(current_balance)}")
    elif choice == "2":
        largest_expenses = top_expenses(book, 3)
        if not largest_expenses:
            print("Chưa có khoản chi nào.")
        for position, transaction in enumerate(largest_expenses, start=1):
            print(f"{position}. {format_tx(transaction)}")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    previous_ms = None
    for size, elapsed_ms, book_bytes in benchmark(SIZES):
        elapsed_text = f"{elapsed_ms:.2f}"
        if previous_ms is not None:
            elapsed_text += f" (x{elapsed_ms / previous_ms:.1f})"
        print(f"{size} | {elapsed_text} | {book_bytes}")
        previous_ms = elapsed_ms


def main():
    book = make_book()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(book)
        elif choice == "2":
            add_menu(book)
        elif choice == "3":
            report_menu(book)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
