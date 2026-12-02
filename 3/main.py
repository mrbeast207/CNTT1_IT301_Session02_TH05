"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: hỏi số lượt k (số nguyên dương), in k lượt gần nhất "<i>. <HH:MM> | <mã thẻ>"."""
    k_text = input("Số lượt cần xem: ").strip()
    if not k_text.isdigit() or int(k_text) == 0:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    k = int(k_text)
    recent_logs = latest(logs, k)
    for idx, item in enumerate(recent_logs, 1):
        print(f"{idx}. {to_text(item[1])} | {item[0]}")


def add_menu(logs):
    """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc "Lỗi: <thông báo>"."""
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")
    try:
        added = add_swipe(logs, card, time_text)
        print(f"Đã ghi lượt {added[0]} lúc {to_text(added[1])}. Tổng {len(logs)} lượt.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def search_menu(logs):
    """Chức năng 3, menu phụ: 1 số lượt của một thẻ, 2 giờ đông nhất."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    sub_choice = input("Chọn tra cứu: ").strip()
    if sub_choice == "1":
        card = input("Mã thẻ: ")
        clean_card = card.strip().upper()
        total = count_card(logs, card)
        print(f"Thẻ {clean_card} quẹt {total} lượt.")
    elif sub_choice == "2":
        hour, count = busiest_hour(logs)
        if hour is None:
            print("Chưa có lượt quẹt nào.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {count} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian của hai thao tác với n = 20.000, 40.000, 80.000 và tỉ lệ so với n trước đó."""
    rows = benchmark(SIZES, number=10)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    prev_count_ms = None
    prev_busy_ms = None

    for n, count_ms, busy_ms in rows:
        if prev_count_ms is None or prev_count_ms == 0:
            count_cell = f"{count_ms:.2f}"
        else:
            ratio_c = count_ms / prev_count_ms
            count_cell = f"{count_ms:.2f} (x{ratio_c:.1f})"

        if prev_busy_ms is None or prev_busy_ms == 0:
            busy_cell = f"{busy_ms:.2f}"
        else:
            ratio_b = busy_ms / prev_busy_ms
            busy_cell = f"{busy_ms:.2f} (x{ratio_b:.1f})"

        print(f"{n} | {count_cell} | {busy_cell}")
        prev_count_ms = count_ms
        prev_busy_ms = busy_ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    logs = make_logs()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            latest_menu(logs)
        elif choice == "2":
            add_menu(logs)
        elif choice == "3":
            search_menu(logs)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()  