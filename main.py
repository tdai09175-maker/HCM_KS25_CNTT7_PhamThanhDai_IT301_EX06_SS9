"""Chương trình menu dòng lệnh lệnh chuyển tiền chờ Agribank. Chạy: python main.py"""
from lenh_cho import make_line, money, submit, pending_total, process, bench_drain, memory_per_item

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    line = make_line()

    show_menu()
    while True:
        print()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            node = line.head
            while node is not None:
                code, account, amount = node.value
                print(f"{code} | {account} | {money(amount)}")
                node = node.next
            print(f"Tổng: {line.size} lệnh, {money(pending_total(line))}")
        elif choice == "2":
            account = input("Tài khoản nhận: ")
            amount = input("Số tiền: ")
            try:
                code, account_value, amount_value = submit(line, account, amount)
                print(f"Đã nhập {code}: {money(amount_value)}. Còn {line.size} lệnh chờ.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            k_text = input("Số lệnh cần xử lý: ")
            try:
                removed = process(line, k_text)
                for code, account, amount in removed:
                    print(f"Đã xử lý {code}: {money(amount)}")
                print(f"Còn {line.size} lệnh chờ.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("n | pop(0) (ms) | remove_first (ms)")
            for n, list_ms, linked_ms in bench_drain(SIZES):
                print(f"{n} | {list_ms:.1f} | {linked_ms:.1f}")
            slot, node = memory_per_item()
            print(f"Bộ nhớ mỗi phần tử: list {slot:.0f} byte, node {node:.0f} byte")
        elif choice == "5":
            print("Agribank cảm ơn quý khách!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()
        print("[menu chính]")


if __name__ == "__main__":
    main()
