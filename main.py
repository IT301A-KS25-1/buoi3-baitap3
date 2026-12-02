"""Chương trình menu dòng lệnh quầy check-in Vietjet. Chạy: python main.py"""

from check_in import (
    make_passengers,
    format_passenger,
    normalize_code,
    parse_count,
    first_k,
    last_k,
    find_linear,
    find_early_stop,
    check_in,
    baggage_stats,
    BAGGAGE_LIMIT
)


def show_menu():
    """In menu chính."""
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    """In danh sách hành khách."""
    for index, passenger in enumerate(passengers, start=1):
        print(f"{index}. {format_passenger(passenger)}")


def view_menu(passengers):
    """Menu xem toàn bộ, k người đầu hoặc k người cuối."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")

    elif choice == "2":
        try:
            k = parse_count(input("Số hành khách: "))
            result = first_k(passengers, k)
            print_list(result)
        except ValueError as error:
            print(f"Lỗi: {error}")

    elif choice == "3":
        try:
            k = parse_count(input("Số hành khách: "))
            result = last_k(passengers, k)
            print_list(result)
        except ValueError as error:
            print(f"Lỗi: {error}")

    else:
        print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    """Nhập thông tin và check-in hành khách."""
    code = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    kg = input("Hành lý ký gửi (kg): ")

    try:
        position = check_in(passengers, code, name, kg)
        normalized_code = normalize_code(code)

        print(
            f"Đã check-in {normalized_code} "
            f"ở vị trí {position}/{len(passengers)}."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")


def find_menu(passengers):
    """Menu tìm kiếm tuần tự hoặc tìm kiếm có dừng sớm."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    choice = input("Chọn cách tìm: ").strip()

    if choice != "1" and choice != "2":
        print("Lựa chọn không hợp lệ.")
        return

    code = input("Mã đặt chỗ: ")

    try:
        normalized_code = normalize_code(code)

        if choice == "1":
            passenger, comparisons = find_linear(
                passengers, normalized_code
            )
            method = "Tìm tuần tự"

        else:
            passenger, comparisons = find_early_stop(
                passengers, normalized_code
            )
            method = "Tìm có dừng sớm"

        if passenger is not None:
            print(
                f"{method}: {format_passenger(passenger)} "
                f"(so sánh {comparisons} mã)."
            )
        else:
            print(
                f"{method}: không có {normalized_code} "
                f"(so sánh {comparisons} mã)."
            )

    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp menu chính."""
    passengers = make_passengers()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            view_menu(passengers)

        elif choice == "2":
            checkin_menu(passengers)

        elif choice == "3":
            find_menu(passengers)

        elif choice == "4":
            total_kg, over_limit = baggage_stats(passengers)

            print(
                f"Tổng hành lý: {total_kg} kg. "
                f"Vượt {BAGGAGE_LIMIT} kg: {over_limit} hành khách."
            )

        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
