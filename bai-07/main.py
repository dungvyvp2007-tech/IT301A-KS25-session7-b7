from lac_xu import (
    MAX_USER_ID,
    MIN_USER_ID,
    benchmark_solutions,
    count_turns,
    format_players_summary,
    format_user_id,
    make_turns,
    record_turn,
    unique_v1,
    unique_v2,
)


def print_main_menu() -> None:
    """In menu chinh cua chuong trinh."""
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def parse_non_negative_int(raw: str) -> int | None:
    """Chuyen chuoi nhap thanh so nguyen khong am neu chi gom chu so."""
    text = raw.strip()
    if not text or not text.isdigit():
        return None
    return int(text)


def handle_record_turn(turns: list[int]) -> None:
    """Xu ly chuc nang 1: ghi luot tham gia."""
    raw = input("Mã người dùng: ")
    user_id = parse_non_negative_int(raw)
    if user_id is None or user_id < MIN_USER_ID or user_id > MAX_USER_ID:
        print("Mã người dùng không hợp lệ. Vui lòng nhập số nguyên từ 000000 đến 999999.")
        return
    total = record_turn(turns, user_id)
    print(f"Đã ghi lượt của {format_user_id(user_id)}. Tổng {total} lượt.")


def handle_unique_players(turns: list[int]) -> None:
    """Xu ly chuc nang 2: chon giai phap va in danh sach nguoi choi."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        players = unique_v1(turns)
    elif choice == "2":
        players = unique_v2(turns)
    else:
        print("Lựa chọn giải pháp không hợp lệ. Vui lòng chọn 1 hoặc 2.")
        return
    print(format_players_summary(players, limit=10))


def handle_count_turns(turns: list[int]) -> None:
    """Xu ly chuc nang 3: dem so luot cua mot nguoi."""
    raw = input("Mã người dùng: ")
    user_id = parse_non_negative_int(raw)
    if user_id is None or user_id < MIN_USER_ID or user_id > MAX_USER_ID:
        print("Mã người dùng không hợp lệ. Vui lòng nhập số nguyên từ 000000 đến 999999.")
        return
    total = count_turns(turns, user_id)
    print(f"Người chơi {format_user_id(user_id)} có {total} lượt.")


def handle_benchmark() -> None:
    """Xu ly chuc nang 4: in bang do so sanh hai giai phap."""
    rows = benchmark_solutions()
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for row in rows:
        print(f"{row['n']} | {row['v1_ms']} | {row['v2_ms']}")


def run_cli() -> None:
    """Chay vong lap chinh cua Shopee Shake Players CLI."""
    turns = make_turns()
    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            handle_record_turn(turns)
        elif choice == "2":
            handle_unique_players(turns)
        elif choice == "3":
            handle_count_turns(turns)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Tạm biệt.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    run_cli()
