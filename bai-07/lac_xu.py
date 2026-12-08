import sys
import timeit

MIN_USER_ID = 0
MAX_USER_ID = 999_999
TOTAL_USER_CODES = MAX_USER_ID - MIN_USER_ID + 1


def make_turns() -> list[int]:
    """Tra ve danh sach mau 8 luot lac xu cua Shopee."""
    return [
        100245,
        532001,
        100245,
        777777,
        3,
        100245,
        888120,
        777777,
    ]


def is_valid_user_id(user_id: int) -> bool:
    """Kiem tra ma nguoi dung co la so nguyen trong khoang 0..999999 hay khong."""
    return isinstance(user_id, int) and not isinstance(user_id, bool) and MIN_USER_ID <= user_id <= MAX_USER_ID


def format_user_id(user_id: int) -> str:
    """Dinh dang ma nguoi dung du 6 chu so."""
    return f"{user_id:06d}"


def record_turn(turns: list[int], user_id: int) -> int:
    """Ghi them mot luot lac hop le va tra ve tong so luot hien tai."""
    if not is_valid_user_id(user_id):
        raise ValueError("Mã người dùng phải là số nguyên từ 000000 đến 999999.")
    turns.append(user_id)
    return len(turns)


def unique_v1(turns: list[int]) -> list[int]:
    """
    Giai phap 1: Do ton tai truc tiep tren danh sach ket qua.
    Giu nguyen thu tu xuat hien dau tien, khong dung dict/set, khong sua turns.
    """
    unique_players: list[int] = []
    for code in turns:
        if code not in unique_players:
            unique_players.append(code)
    return unique_players


def unique_v2(turns: list[int]) -> list[int]:
    """
    Giai phap 2: Dung mang danh dau kich thuoc 1.000.000 theo chi so ma nguoi dung.
    Thoi gian O(n), bo nho phu co dinh cho mien gia tri 0..999999.
    """
    seen: list[bool] = [False] * TOTAL_USER_CODES
    unique_players: list[int] = []
    for code in turns:
        if not seen[code]:
            seen[code] = True
            unique_players.append(code)
    return unique_players


def count_turns(turns: list[int], user_id: int) -> int:
    """Dem so luot lac cua mot nguoi dung ma khong lam thay doi danh sach turns."""
    if not is_valid_user_id(user_id):
        raise ValueError("Mã người dùng phải là số nguyên từ 000000 đến 999999.")
    total = 0
    for code in turns:
        if code == user_id:
            total += 1
    return total


def format_players_summary(players: list[int], limit: int = 10) -> str:
    """Dinh dang chuoi '<k> người chơi: ...' (toi da 10 ma dau, du 6 chu so)."""
    shown = [format_user_id(code) for code in players[:limit]]
    if not shown:
        return "0 người chơi:"
    return f"{len(players)} người chơi: " + ", ".join(shown)


def benchmark_solutions(
    sizes: tuple[int, ...] = (2_000, 4_000, 8_000),
    repeat: int = 5,
) -> list[dict[str, float | int]]:
    """Do thoi gian chay unique_v1 va unique_v2 bang timeit cho cac kich thuoc n."""
    rows: list[dict[str, float | int]] = []
    for n in sizes:
        sample_turns = [((i * 7919) + (i % 13) * 101) % TOTAL_USER_CODES for i in range(n)]
        t1 = timeit.Timer(lambda data=sample_turns: unique_v1(data))
        t2 = timeit.Timer(lambda data=sample_turns: unique_v2(data))
        ms_v1 = round(min(t1.repeat(repeat=repeat, number=1)) * 1000.0, 1)
        ms_v2 = round(min(t2.repeat(repeat=repeat, number=1)) * 1000.0, 1)
        rows.append(
            {
                "n": n,
                "v1_ms": ms_v1,
                "v2_ms": ms_v2,
            }
        )
    return rows


def seen_array_sizeof_bytes() -> int:
    """Tra ve kich thuoc byte cua mang danh dau 1.000.000 phan tu qua sys.getsizeof."""
    seen: list[bool] = [False] * TOTAL_USER_CODES
    return sys.getsizeof(seen)
