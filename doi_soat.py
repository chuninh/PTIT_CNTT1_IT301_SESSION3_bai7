
import random
import timeit


def make_books():
    """Tạo hai sổ giao dịch mẫu."""
    system_book = [
        ["VP1001", 120000],
        ["VP1002", 250000],
        ["VP1003", 89000],
        ["VP1005", 500000],
        ["VP1006", 3340000],
    ]

    bank_book = [
        ["VP1001", 120000],
        ["VP1002", 250000],
        ["VP1003", 98000],
        ["VP1004", 400000],
        ["VP1006", 3025000],
    ]

    return (
        [tx.copy() for tx in system_book],
        [tx.copy() for tx in bank_book]
    )


def make_big_books(n):
    """Tạo hai sổ lớn để đo hiệu năng."""
    rng = random.Random(42 + n)

    system_book = []
    bank_book = []

    for i in range(n):
        tx_id = f"VP{i + 1000:06d}"
        amount = rng.randint(10000, 10000000)
        system_book.append([tx_id, amount])

    # Tạo sổ ngân hàng có một số giao dịch bị thay đổi.
    for i in range(n):
        tx_id = f"VP{i + 1000:06d}"

        if i % 10 == 0:
            amount = system_book[i][1] + 1000
        else:
            amount = system_book[i][1]

        bank_book.append([tx_id, amount])

    # Thêm giao dịch chỉ có ở ngân hàng.
    for i in range(n // 10):
        tx_id = f"VP{n + 1000 + i:06d}"
        amount = rng.randint(10000, 10000000)
        bank_book.append([tx_id, amount])

    rng.shuffle(system_book)
    rng.shuffle(bank_book)

    return system_book, bank_book


def add_tx(book, tx_id, amount):
    """
    Thêm giao dịch vào sổ.

    Raises:
        ValueError: Lỗi: Mã giao dịch phải có dạng VP và ít nhất 4 chữ số
        ValueError: Lỗi: Mã giao dịch đã tồn tại trong sổ
        ValueError: Lỗi: Số tiền phải là số nguyên dương
    """
    tx_id = tx_id.strip().upper()

    if (
        len(tx_id) < 6
        or not tx_id.startswith("VP")
        or not tx_id[2:].isdigit()
    ):
        raise ValueError(
            "Lỗi: Mã giao dịch phải có dạng VP và ít nhất 4 chữ số"
        )

    if type(amount) is not int or amount <= 0:
        raise ValueError("Lỗi: Số tiền phải là số nguyên dương")

    for tx in book:
        if tx[0] == tx_id:
            raise ValueError("Lỗi: Mã giao dịch đã tồn tại trong sổ")

    book.append([tx_id, amount])


def reconcile_v1(system_book, bank_book):
    """Giải pháp 1: Duyệt lồng nhau để đối soát."""
    only_system = []
    only_bank = []
    different_amount = []

    # Kiểm tra từng giao dịch trong sổ hệ thống.
    for system_tx in system_book:
        found = False

        for bank_tx in bank_book:
            if system_tx[0] == bank_tx[0]:
                found = True

                if system_tx[1] != bank_tx[1]:
                    different_amount.append(
                        [system_tx[0], system_tx[1], bank_tx[1]]
                    )

                break

        if not found:
            only_system.append(system_tx[0])

    # Kiểm tra giao dịch chỉ có ở ngân hàng.
    for bank_tx in bank_book:
        found = False

        for system_tx in system_book:
            if bank_tx[0] == system_tx[0]:
                found = True
                break

        if not found:
            only_bank.append(bank_tx[0])

    only_system.sort()
    only_bank.sort()
    different_amount.sort()

    return only_system, only_bank, different_amount


def reconcile_v2(system_book, bank_book):
    """Giải pháp 2: Sắp xếp bản sao và sử dụng hai con trỏ."""
    system_sorted = sorted(system_book, key=lambda tx: tx[0])
    bank_sorted = sorted(bank_book, key=lambda tx: tx[0])

    only_system = []
    only_bank = []
    different_amount = []

    i = 0
    j = 0

    while i < len(system_sorted) and j < len(bank_sorted):
        system_tx = system_sorted[i]
        bank_tx = bank_sorted[j]

        if system_tx[0] < bank_tx[0]:
            only_system.append(system_tx[0])
            i += 1

        elif system_tx[0] > bank_tx[0]:
            only_bank.append(bank_tx[0])
            j += 1

        else:
            if system_tx[1] != bank_tx[1]:
                different_amount.append(
                    [system_tx[0], system_tx[1], bank_tx[1]]
                )

            i += 1
            j += 1

    # Các giao dịch còn lại trong sổ hệ thống.
    while i < len(system_sorted):
        only_system.append(system_sorted[i][0])
        i += 1

    # Các giao dịch còn lại trong sổ ngân hàng.
    while j < len(bank_sorted):
        only_bank.append(bank_sorted[j][0])
        j += 1

    return only_system, only_bank, different_amount


def benchmark():
    """So sánh thời gian thực hiện hai giải pháp."""
    sizes = [1000, 2000, 4000]

    print("\n========== SO SÁNH HIỆU NĂNG ==========")
    print("n | Giải pháp 1 (ms) | Giải pháp 2 (ms)")

    previous_v1 = None
    previous_v2 = None

    results = []

    for n in sizes:
        system_book, bank_book = make_big_books(n)

        time_v1 = min(
            timeit.repeat(
                lambda: reconcile_v1(system_book, bank_book),
                number=1,
                repeat=3
            )
        )

        time_v2 = min(
            timeit.repeat(
                lambda: reconcile_v2(system_book, bank_book),
                number=1,
                repeat=3
            )
        )

        ms_v1 = time_v1 * 1000
        ms_v2 = time_v2 * 1000

        if previous_v1 is None:
            ratio_v1 = ""
            ratio_v2 = ""
        else:
            ratio_v1 = f" (x{time_v1 / previous_v1:.1f})"
            ratio_v2 = f" (x{time_v2 / previous_v2:.1f})"

        print(
            f"{n} | {ms_v1:.3f}{ratio_v1} | "
            f"{ms_v2:.3f}{ratio_v2}"
        )

        results.append([n, ms_v1, ms_v2])

        previous_v1 = time_v1
        previous_v2 = time_v2

    return results
