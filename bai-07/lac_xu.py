"""
Module lac_xu.py
Chứa các hàm xử lý nghiệp vụ cho minigame Lắc xu Shopee.
Tuyệt đối không sử dụng dict, set và không gọi input()/print() trong module này.
"""

import random
import time

MAX_USER_ID = 999999


def make_turns():
    """Trả về danh sách 8 lượt lắc mẫu ban đầu."""
    return [100245, 532001, 100245, 777777, 3, 100245, 888120, 532001]


def parse_user_id(raw_text):
    """
    Kiểm tra và chuyển đổi chuỗi nhập vào thành mã người dùng hợp lệ (0..999999).
    Trả về số nguyên nếu hợp lệ, ngược lại trả về None.
    """
    if raw_text is None:
        return None
    text = raw_text.strip()
    # Chỉ chấp nhận chuỗi toàn chữ số (loại bỏ số âm, chữ cái, ký tự đặc biệt, rỗng)
    if not text or not text.isdigit():
        return None
    user_id = int(text)
    if 0 <= user_id <= MAX_USER_ID:
        return user_id
    return None


def format_user_id(user_id):
    """Định dạng mã người dùng thành chuỗi đủ 6 chữ số (thêm số 0 ở đầu nếu thiếu)."""
    return f"{user_id:06d}"


def add_turn(turns, user_id):
    """Ghi nhận thêm một lượt lắc hợp lệ vào cuối danh sách."""
    turns.append(user_id)


def count_turns(turns, user_id):
    """Đếm số lượt lắc của một mã người dùng cụ thể."""
    total = 0
    for item in turns:
        if item == user_id:
            total += 1
    return total


def unique_v1(turns):
    """
    Giải pháp 1: Lọc danh sách người chơi duy nhất giữ nguyên thứ tự đầu tiên
    bằng cách duyệt tuần tự kiểm tra phần tử đã có trong danh sách kết quả chưa.
    Độ phức tạp: O(n^2). Không làm thay đổi danh sách turns gốc.
    """
    unique_players = []
    for user_id in turns:
        if user_id not in unique_players:
            unique_players.append(user_id)
    return unique_players


def unique_v2(turns):
    """
    Giải pháp 2: Lọc danh sách người chơi duy nhất giữ nguyên thứ tự đầu tiên
    bằng mảng đánh dấu trực tiếp kích thước 1.000.000 (chỉ dùng list).
    Độ phức tạp: O(n). Không làm thay đổi danh sách turns gốc.
    """
    seen = [False] * (MAX_USER_ID + 1)
    unique_players = []
    for user_id in turns:
        if not seen[user_id]:
            seen[user_id] = True
            unique_players.append(user_id)
    return unique_players


def benchmark_unique(sizes=(2000, 4000, 8000)):
    """
    Đo thời gian thực thi (ms) của unique_v1 và unique_v2 trên các kích thước dữ liệu mẫu.
    Trả về danh sách các tuple: (n, time_v1_ms, time_v2_ms).
    """
    results = []
    rng = random.Random(42)  # Cố định seed để kết quả đo ổn định, tái lập được
    for n in sizes:
        sample_turns = [rng.randint(0, MAX_USER_ID) for _ in range(n)]

        start_v1 = time.perf_counter()
        res_v1 = unique_v1(sample_turns)
        elapsed_v1_ms = (time.perf_counter() - start_v1) * 1000.0

        start_v2 = time.perf_counter()
        res_v2 = unique_v2(sample_turns)
        elapsed_v2_ms = (time.perf_counter() - start_v2) * 1000.0

        # Đảm bảo tính đúng đắn giữa hai giải pháp
        assert res_v1 == res_v2
        results.append((n, elapsed_v1_ms, elapsed_v2_ms))
    return results