"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00]. Nhật ký xếp theo thời gian, cũ trước mới sau.
"""
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi "HH:MM" thành số phút từ 00:00. Sai dạng hoặc ngoài 00:00-23:59 báo
    ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")."""
    err_msg = "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
    clean = text.strip()
    parts = clean.split(":")
    if len(parts) != 2:
        raise ValueError(err_msg)

    hour_str, minute_str = parts
    # Bắt buộc đúng 2 chữ số cho giờ và phút (ví dụ "08:05", không nhận "7:05")
    if len(hour_str) != 2 or len(minute_str) != 2:
        raise ValueError(err_msg)
    if not (hour_str.isdigit() and minute_str.isdigit()):
        raise ValueError(err_msg)

    hour = int(hour_str)
    minute = int(minute_str)
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(err_msg)

    return hour * 60 + minute


def latest(logs, k):
    """List k lượt gần nhất, mới nhất trước (ít hơn k thì trả tất cả); không làm đổi logs."""
    if k <= 0 or not logs:
        return []
    # Lấy tối đa k phần tử cuối rồi đảo ngược để lượt mới nhất đứng trước
    recent = logs[-k:]
    return [item[:] for item in reversed(recent)]


def add_swipe(logs, card, time_text):
    """Ghi lượt quẹt vào cuối nhật ký, trả về lượt mới. Lỗi (nhật ký giữ nguyên):
    "Mã thẻ phải gồm VT và 4 chữ số", thông báo của parse_time,
    "Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)"."""
    norm_card = card.strip().upper()
    if not (len(norm_card) == 6 and norm_card.startswith("VT") and norm_card[2:].isdigit()):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    minutes = parse_time(time_text)

    if logs and minutes < logs[-1][1]:
        prev_text = to_text(logs[-1][1])
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({prev_text})")

    new_entry = [norm_card, minutes]
    logs.append(new_entry)
    return new_entry


def count_card(logs, card):
    """Số lượt quẹt của một thẻ (không phân biệt hoa thường)."""
    target = card.strip().upper()
    return sum(1 for item in logs if item[0].strip().upper() == target)


def busiest_hour(logs):
    """(giờ đông nhất 0-23, số lượt trong giờ đó); bằng nhau lấy giờ sớm hơn; nhật ký rỗng trả (None, 0).
    Dùng một list 24 bộ đếm: bộ nhớ phụ không tăng theo số lượt."""
    if not logs:
        return (None, 0)

    hour_counts = [0] * 24
    for item in logs:
        hour = item[1] // 60
        if 0 <= hour < 24:
            hour_counts[hour] += 1

    best_hour = 0
    best_count = hour_counts[0]
    # Dùng '>' để khi số lượt bằng nhau luôn giữ giờ sớm hơn
    for h in range(1, 24):
        if hour_counts[h] > best_count:
            best_hour = h
            best_count = hour_counts[h]

    return (best_hour, best_count)


def benchmark(sizes, number=10):
    """Đo bằng timeit trên make_big_logs(n) với từng n trong sizes. Trả về list bộ
    (n, ms một lần count_card(logs, "VT1000"), ms một lần busiest_hour(logs))."""
    results = []
    for n in sizes:
        logs = make_big_logs(n)
        t_count = timeit.timeit(lambda: count_card(logs, "VT1000"), number=number) / number * 1000.0
        t_busy = timeit.timeit(lambda: busiest_hour(logs), number=number) / number * 1000.0
        results.append((n, t_count, t_busy))
    return results