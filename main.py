"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove."""
from nhap_lo import make_stock, parse_batch, first_duplicate, import_batch, position_of


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu; giữ song song stock, known và positions."""
    stock = make_stock()
    known = set(stock)
    positions = {code: index for index, code in enumerate(stock, 1)}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for index, code in enumerate(stock, 1):
                print("%d. %s" % (index, code))
            print("Có %d mã" % len(stock))
        elif choice == "2":
            text = input("Các mã (cách nhau bởi dấu phẩy): ")
            try:
                codes = parse_batch(text)
            except ValueError as error:
                print("Lỗi:", str(error))
                continue

            duplicate = first_duplicate(codes)
            if duplicate is None:
                print("Lô %d mã: không có mã lặp" % len(codes))
            else:
                first_position, duplicate_position = duplicate
                code = codes[duplicate_position - 1]
                print("Lô %d mã: mã thứ %d lặp lại mã thứ %d (%s)" % (
                    len(codes), duplicate_position, first_position, code))
        elif choice == "3":
            text = input("Các mã (cách nhau bởi dấu phẩy): ")
            try:
                codes = parse_batch(text)
            except ValueError as error:
                print("Lỗi:", str(error))
                continue

            added, skipped = import_batch(stock, known, codes)
            for index, code in enumerate(stock, 1):
                positions[code] = index

            print("Đã nhập %d mã, bỏ %d mã trùng" % (added, len(skipped)))
            if skipped:
                print("Mã bị bỏ: " + ", ".join(skipped))
        elif choice == "4":
            text = input("Nhập mã đơn: ")
            try:
                position = position_of(positions, text)
            except ValueError as error:
                print("Lỗi:", str(error))
                continue

            code = text.strip().upper()
            if position is None:
                print("Chưa có mã " + code)
            else:
                print("Mã %s ở vị trí %d" % (code, position))
        elif choice == "5":
            print("Hệ thống có %d mã. Tạm biệt!" % len(stock))
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
