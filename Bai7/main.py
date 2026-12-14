"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
import sys

from lac_xu import (
    add_turn,
    benchmark,
    count_turns,
    is_valid_user_id,
    make_turns,
    parse_user_id,
    unique_v1,
    unique_v2,
)

SIZES = (2000, 4000, 8000)


def read_line(prompt):
    """In lời nhắc và đọc một dòng; trả về None khi hết dữ liệu đầu vào."""
    print(prompt, end="", flush=True)
    line = sys.stdin.readline()
    if line == "":
        return None
    return line.rstrip("\r\n")


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()

    while True:
        show_menu()
        choice = read_line("Chọn chức năng (1-5): ")
        if choice is None:
            print("Đã khóa minigame. Tạm biệt!")
            return

        match choice.strip():
            case "1":
                user_text = read_line("Mã người dùng: ")
                if user_text is not None and is_valid_user_id(user_text):
                    user_id = add_turn(turns, user_text)
                    print(f"Đã ghi lượt của {user_id:06d}. Tổng {len(turns)} lượt.")
                else:
                    print("Lỗi: Mã người dùng phải là số từ 0 đến 999999")
            case "2":
                print("1. Giải pháp 1  2. Giải pháp 2")
                solution = read_line("Chọn giải pháp: ")
                if solution is None:
                    print("Lựa chọn không hợp lệ.")
                    continue
                match solution.strip():
                    case "1":
                        players = unique_v1(turns)
                    case "2":
                        players = unique_v2(turns)
                    case _:
                        print("Lựa chọn không hợp lệ.")
                        continue
                formatted_players = ", ".join(
                    f"{user_id:06d}" for user_id in players[:10]
                )
                print(f"{len(players)} người chơi: {formatted_players}")
            case "3":
                user_text = read_line("Mã người dùng: ")
                if user_text is not None and is_valid_user_id(user_text):
                    user_id = parse_user_id(user_text)
                    total = count_turns(turns, user_id)
                    print(f"{user_id:06d} đã lắc {total} lượt.")
                else:
                    print("Lỗi: Mã người dùng phải là số từ 0 đến 999999")
            case "4":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for size, first_ms, second_ms in benchmark(SIZES):
                    print(f"{size} | {first_ms:.1f} | {second_ms:.1f}")
            case "5":
                print("Đã khóa minigame. Tạm biệt!")
                return
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
