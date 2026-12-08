"""
Module main.py
Chương trình giao diện dòng lệnh (CLI) cho Shopee Shake Players.
"""

from lac_xu import (
    add_turn,
    benchmark_unique,
    count_turns,
    format_user_id,
    make_turns,
    parse_user_id,
    unique_v1,
    unique_v2,
)


def print_menu():
    """Hiển thị menu chính của chương trình."""
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def handle_add_turn(turns):
    """Xử lý chức năng 1: Ghi lượt tham gia."""
    raw_id = input("Mã người dùng: ")
    user_id = parse_user_id(raw_id)
    if user_id is None:
        print("Mã người dùng không hợp lệ (phải là số nguyên từ 0 đến 999999).")
        return
    add_turn(turns, user_id)
    print(f"Đã ghi lượt của {format_user_id(user_id)}. Tổng {len(turns)} lượt.")


def handle_list_players(turns):
    """Xử lý chức năng 2: Hiển thị danh sách người chơi duy nhất."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    sub_choice = input("Chọn giải pháp: ").strip()
    if sub_choice == "1":
        players = unique_v1(turns)
    elif sub_choice == "2":
        players = unique_v2(turns)
    else:
        print("Giải pháp không hợp lệ.")
        return

    first_ten = [format_user_id(uid) for uid in players[:10]]
    formatted_list = ", ".join(first_ten)
    if formatted_list:
        print(f"{len(players)} người chơi: {formatted_list}")
    else:
        print("0 người chơi:")


def handle_count_turns(turns):
    """Xử lý chức năng 3: Đếm số lượt của một người dùng."""
    raw_id = input("Mã người dùng: ")
    user_id = parse_user_id(raw_id)
    if user_id is None:
        print("Mã người dùng không hợp lệ (phải là số nguyên từ 0 đến 999999).")
        return
    total = count_turns(turns, user_id)
    print(f"Người dùng {format_user_id(user_id)} có {total} lượt.")


def handle_benchmark():
    """Xử lý chức năng 4: Đo và so sánh thời gian chạy hai giải pháp."""
    results = benchmark_unique((2000, 4000, 8000))
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, t1, t2 in results:
        print(f"{n} | {t1:.1f} | {t2:.1f}")


def main():
    """Vòng lặp điều khiển chính của ứng dụng CLI."""
    turns = make_turns()
    while True:
        print_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            handle_add_turn(turns)
        elif choice == "2":
            handle_list_players(turns)
        elif choice == "3":
            handle_count_turns(turns)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()