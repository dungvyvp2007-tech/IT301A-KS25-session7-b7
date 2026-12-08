import subprocess
import sys
import time

from lac_xu import (
    count_turns,
    format_players_summary,
    make_turns,
    record_turn,
    unique_v1,
    unique_v2,
)


def test_1_first_seen_order_and_v1_v2_equivalence() -> None:
    """Muc 1: Giu thu tu luot dau va ket qua v1 == v2 tren du lieu mau."""
    turns = make_turns()
    snapshot = list(turns)
    res_v1 = unique_v1(turns)
    res_v2 = unique_v2(turns)
    assert turns == snapshot
    assert res_v1 == res_v2
    assert res_v1[0] == 100245
    assert res_v1.count(100245) == 1
    assert format_players_summary(res_v1) == "5 người chơi: 100245, 532001, 777777, 000003, 888120"


def test_2_boundary_codes_and_record_turn() -> None:
    """Muc 2: Ma bien 0 va 999999, dinh dang 000003 va ghi luot moi."""
    turns = make_turns()
    total = record_turn(turns, 999)
    assert total == 9
    assert turns[-1] == 999
    assert record_turn(turns, 0) == 10
    assert record_turn(turns, 999999) == 11
    assert count_turns(turns, 100245) == 3


def test_3_empty_turns() -> None:
    """Muc 3: Danh sach rong tra ve list rong."""
    assert unique_v1([]) == []
    assert unique_v2([]) == []
    assert count_turns([], 0) == 0


def test_4_trap_1_first_appearance_priority() -> None:
    """Muc 3 (Bay 1): 100245 o luot 1, 3, 6 chi xuat hien 1 lan o dau."""
    sample = [100245, 500, 100245, 600, 700, 100245]
    assert unique_v1(sample) == [100245, 500, 600, 700]
    assert unique_v2(sample) == [100245, 500, 600, 700]


def test_5_trap_2_and_3_boundaries_and_empty() -> None:
    """Muc 3 (Bay 2 & 3): Ma 0, 999999 va mang rong."""
    edge_turns = [999999, 0, 999999, 3, 0]
    assert unique_v1(edge_turns) == [999999, 0, 3]
    assert unique_v2(edge_turns) == [999999, 0, 3]
    assert format_players_summary(unique_v2(edge_turns)) == "3 người chơi: 999999, 000000, 000003"


def test_6_trap_4_300k_turns_under_1s() -> None:
    """Muc 3 (Bay 4): 300.000 luot xu ly bang unique_v2 trong duoi 1 giay."""
    big_turns = [(i * 104729) % 1_000_000 for i in range(300_000)]
    start = time.perf_counter()
    res = unique_v2(big_turns)
    elapsed = time.perf_counter() - start
    assert len(res) > 0
    assert elapsed < 1.0


def test_7_run_main_cli_with_valid_and_invalid_inputs() -> None:
    """Muc 7: Chay main.py voi chuoi lua chon gom du lieu sai va kiem tra thong bao."""
    script_inputs = "\n".join(
        [
            "9",          # menu chinh sai
            "1",          # ghi luot sai (vuot 999999)
            "1000000",
            "1",          # ghi luot sai (co chu)
            "abc",
            "1",          # ghi luot hop le
            "000999",
            "2",          # menu phu sai
            "3",
            "2",          # chon giai phap 2
            "2",
            "3",          # dem so luot cua 100245
            "100245",
            "4",          # do so sanh 2 giai phap
            "5",          # thoat
        ]
    ) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=script_inputs,
        text=True,
        capture_output=True,
        check=True,
        timeout=30,
    )
    out = proc.stdout
    assert "===== SHOPEE - MINIGAME LẮC XU =====" in out
    assert "Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5." in out
    assert "Mã người dùng không hợp lệ. Vui lòng nhập số nguyên từ 000000 đến 999999." in out
    assert "Đã ghi lượt của 000999. Tổng 9 lượt." in out
    assert "Lựa chọn giải pháp không hợp lệ. Vui lòng chọn 1 hoặc 2." in out
    assert "5 người chơi: 100245, 532001, 777777, 000003, 888120" in out
    assert "Người chơi 100245 có 3 lượt." in out
    assert "n | giải pháp 1 (ms) | giải pháp 2 (ms)" in out
    assert "Tạm biệt." in out


def main() -> None:
    tests = [
        test_1_first_seen_order_and_v1_v2_equivalence,
        test_2_boundary_codes_and_record_turn,
        test_3_empty_turns,
        test_4_trap_1_first_appearance_priority,
        test_5_trap_2_and_3_boundaries_and_empty,
        test_6_trap_4_300k_turns_under_1s,
        test_7_run_main_cli_with_valid_and_invalid_inputs,
    ]
    for idx, test_fn in enumerate(tests, start=1):
        test_fn()
        print(f"[PASS] Muc {idx}: {test_fn.__doc__}")
    print("Tat ca 7 muc kiem tra deu dat.")


if __name__ == "__main__":
    main()
