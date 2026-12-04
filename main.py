
from doi_soat import (
    make_books,
    add_tx,
    reconcile_v1,
    reconcile_v2,
    benchmark
)


def show_summary(system_book, bank_book):
    """Chức năng 1: Xem tổng số giao dịch và tổng tiền."""

    system_total = sum(tx[1] for tx in system_book)
    bank_total = sum(tx[1] for tx in bank_book)

    print(
        f"Hệ thống: {len(system_book)} giao dịch, "
        f"tổng {system_total:,}đ"
    )

    print(
        f"Ngân hàng: {len(bank_book)} giao dịch, "
        f"tổng {bank_total:,}đ"
    )


def add_transaction(system_book, bank_book):
    """Chức năng 2: Thêm giao dịch vào một sổ."""

    print("\n1. Thêm vào sổ hệ thống")
    print("2. Thêm vào sổ ngân hàng")

    choice = input("Chọn sổ: ").strip()

    if choice == "1":
        selected_book = system_book

    elif choice == "2":
        selected_book = bank_book

    else:
        print("Lựa chọn không hợp lệ.")
        return

    tx_id = input("Nhập mã giao dịch: ")
    amount_text = input("Nhập số tiền: ")

    try:
        amount = int(amount_text)
        add_tx(selected_book, tx_id, amount)
        print("Đã thêm giao dịch thành công.")

    except ValueError as error:
        print(error)


def print_reconciliation(result):
    """In kết quả đối soát."""

    only_system, only_bank, different_amount = result

    only_system.sort()
    only_bank.sort()
    different_amount.sort()

    if only_system:
        print("Chỉ có ở hệ thống: " + ", ".join(only_system))
    else:
        print("Chỉ có ở hệ thống: (không có)")

    if only_bank:
        print("Chỉ có ở ngân hàng: " + ", ".join(only_bank))
    else:
        print("Chỉ có ở ngân hàng: (không có)")

    if different_amount:
        details = []

        for tx_id, system_amount, bank_amount in different_amount:
            details.append(
                f"{tx_id} hệ thống {system_amount:,}đ, "
                f"ngân hàng {bank_amount:,}đ"
            )

        print("Lệch số tiền: " + "; ".join(details))

    else:
        print("Lệch số tiền: (không có)")


def reconciliation_menu(system_book, bank_book):
    """Chức năng 3: Chọn giải pháp đối soát."""

    print("\n1. Giải pháp 1  2. Giải pháp 2")

    choice = input("Chọn giải pháp: ").strip()

    if choice == "1":
        result = reconcile_v1(system_book, bank_book)

    elif choice == "2":
        result = reconcile_v2(system_book, bank_book)

    else:
        print("Lựa chọn không hợp lệ.")
        return

    print_reconciliation(result)


def main():
    system_book, bank_book = make_books()

    while True:
        print("\n===== VNPAY - ĐỐI SOÁT CUỐI NGÀY =====")
        print("1. Xem tóm tắt hai sổ")
        print("2. Thêm giao dịch")
        print("3. Đối soát")
        print("4. Đo so sánh hai giải pháp")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_summary(system_book, bank_book)

        elif choice == "2":
            add_transaction(system_book, bank_book)

        elif choice == "3":
            reconciliation_menu(system_book, bank_book)

        elif choice == "4":
            benchmark()

        elif choice == "5":
            print("Đã lưu biên bản đối soát. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
