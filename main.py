from cuoc_taxi import (
    LIMITS,
    RATES,
    parse_distance_tenths,
    format_vnd,
    format_tenths_km,
    compute_fare_tenths,
    compute_batch_fares,
)


def print_main_menu(seats):
    print(f"===== VINASUN - TÍNH CƯỚC (XE {seats} CHỖ) =====")
    print("1. Xem bảng cước")
    print("2. Chọn loại xe")
    print("3. Tính cước một chuyến")
    print("4. Tính cước nhiều chuyến")
    print("5. Thoát")


def handle_rates(seats):
    rates = RATES[seats]
    print(f"Bậc 1 (đến {LIMITS[0] / 10:.1f} km): {format_vnd(rates[0])}/km")
    print(f"Bậc 2 (đến {LIMITS[1] / 10:.1f} km): {format_vnd(rates[1])}/km")
    print(f"Bậc 3 (đến {LIMITS[2] / 10:.1f} km): {format_vnd(rates[2])}/km")
    print(f"Bậc 4 (trên {LIMITS[2] / 10:.1f} km): {format_vnd(rates[3])}/km")


def handle_select_seats(seats):
    while True:
        choice = input("Chọn loại xe (4 hoặc 7): ").strip()
        if choice == "4":
            print("Đang tính cho xe 4 chỗ")
            return 4
        if choice == "7":
            print("Đang tính cho xe 7 chỗ")
            return 7
        print("Lỗi: Loại xe phải là 4 hoặc 7")


def handle_single_trip(seats):
    raw = input("Quãng đường (km): ")
    tenths = parse_distance_tenths(raw)
    if tenths is None:
        print("Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân")
        return
    tier, fare = compute_fare_tenths(tenths, seats)
    print(f"{format_tenths_km(tenths)} km | bậc {tier} | {format_vnd(fare)}")


def handle_batch_trips(seats):
    raw = input("Danh sách quãng đường (cách nhau bởi ;): ")
    result, err = compute_batch_fares(raw, seats)
    if err is not None:
        print(f"Lỗi: {err}")
        return
    items, total_fare = result
    for tenths, tier, fare in items:
        print(f"{format_tenths_km(tenths)} km | bậc {tier} | {format_vnd(fare)}")
    print(f"Tổng {len(items)} chuyến: {format_vnd(total_fare)}")


def main():
    seats = 4
    while True:
        print_main_menu(seats)
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            handle_rates(seats)
        elif choice == "2":
            seats = handle_select_seats(seats)
        elif choice == "3":
            handle_single_trip(seats)
        elif choice == "4":
            handle_batch_trips(seats)
        elif choice == "5":
            break
        else:
            print("Lỗi: Lựa chọn phải từ 1 đến 5")


if __name__ == "__main__":
    main()
