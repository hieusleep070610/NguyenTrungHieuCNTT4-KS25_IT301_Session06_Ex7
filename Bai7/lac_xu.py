"""Nghiệp vụ lọc người chơi minigame "Lắc xu" của Shopee.

Mỗi lượt tham gia ghi mã người dùng là số nguyên từ 0 đến MAX_ID (người dùng có thể lắc nhiều lần).
Danh sách lượt tham gia là list số nguyên theo thứ tự thời gian. Không dùng dict, set.
"""
import timeit

MAX_ID = 999999
SAMPLE = [100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]


def make_turns():
    """Có sẵn. Trả về bản sao các lượt mẫu."""
    return SAMPLE[:]


def make_big_turns(n):
    """Có sẵn. n lượt giả lập, khoảng một nửa là người chơi lặp lại."""
    return [(k * 7919) % (n // 2 + 1) * 37 % (MAX_ID + 1) for k in range(n)]


def is_valid_user_id(text):
    """Kiểm tra chuỗi mã có biểu diễn số nguyên trong miền cho phép."""
    value = text.strip()
    if not value or any(character < "0" or character > "9" for character in value):
        return False

    normalized = value.lstrip("0") or "0"
    return len(normalized) < 6 or (
        len(normalized) == 6 and normalized <= str(MAX_ID)
    )


def parse_user_id(text):
    """Chuyển chuỗi mã thành số nguyên hợp lệ hoặc báo lỗi theo hợp đồng."""
    if not is_valid_user_id(text):
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
    return int(text.strip())


def add_turn(turns, text):
    """Ghi một lượt; mã là số nguyên 0..MAX_ID (gõ đủ 6 chữ số hoặc ít hơn), sai báo ValueError("Mã người dùng phải là số từ 0 đến 999999")."""
    user_id = parse_user_id(text)
    turns.append(user_id)
    return user_id


def unique_v1(turns):
    """Giải pháp 1. List mã người chơi, mỗi người một lần, theo thứ tự lượt đầu tiên của họ; không làm đổi turns."""
    players = []
    for user_id in turns:
        if user_id not in players:
            players.append(user_id)
    return players


def unique_v2(turns):
    """Giải pháp 2: cùng kết quả với giải pháp 1, cách làm khác, nhanh hơn rõ rệt; 300.000 lượt trong 1 giây. Không dùng dict, set."""
    seen = bytearray((MAX_ID + 1 + 7) // 8)
    players = []
    for user_id in turns:
        byte_index = user_id >> 3
        bit_mask = 1 << (user_id & 7)
        if not seen[byte_index] & bit_mask:
            seen[byte_index] |= bit_mask
            players.append(user_id)
    return players


def count_turns(turns, user):
    """Số lượt của một mã."""
    if type(user) is not int or user < 0 or user > MAX_ID:
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
    return turns.count(user)


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_turns(n): đo bằng timeit một lần mỗi giải pháp (ms). Trả về list bộ (n, ms 1, ms 2)."""
    rows = []
    for size in sizes:
        turns = make_big_turns(size)
        first_ms = timeit.timeit(lambda: unique_v1(turns), number=number) * 1000
        second_ms = timeit.timeit(lambda: unique_v2(turns), number=number) * 1000
        rows.append((size, first_ms, second_ms))
    return rows
