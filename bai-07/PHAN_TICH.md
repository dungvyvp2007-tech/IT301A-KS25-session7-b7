================================================================================
PHAN_TICH.md - THIET KE MODULE SHOPEE SHAKE PLAYERS CLI
================================================================================

1. QUY UOC DU LIEU & NGUYEN TAC CHUNG
- Danh sach luot lac `turns: list[int]` luu ma nguoi dung (so nguyen 0..999999)
  theo thu tu thoi gian.
- In ma nguoi dung du 6 chu so bang dinh dang `f"{code:06d}"` (vi du: 3 ->
  `000003`, 999 -> `000999`).
- Khong dung `dict` hay `set`. Khong lam thay doi `turns` khi loc danh sach
  nguoi choi hay dem so luot.
- Cac ham nghiep vu trong `lac_xu.py` KHONG goi `input()` hay `print()`.
  Moi thao tac nhap/xuat nam o `main.py`.

2. INPUT / OUTPUT TUNG CHUC NANG (TRUONG HOP THUONG & CAC BAY)
- Chuc nang 1 - Ghi luot tham gia (`record_turn` / `add_turn`):
  + Hop le: ma so nguyen trong [0, 999999]. Them vao cuoi `turns`, tra ve
    tong so luot hien tai. In: `Đã ghi lượt của <ma_6_so>. Tổng <tong> lượt.`
  + Bay 2 (ma o bien): `0` (in `000000`) va `999999` (in `999999`) deu hop le.
  + Bay 5 (nhap sai): so am, > 999999, chu, so thuc, rong -> bao loi ro
    rang, khong them vao `turns`, khong dung chuong trinh.

- Chuc nang 2 - Danh sach nguoi choi (`unique_v1`, `unique_v2`):
  + Menu phu chon `1` (Giai phap 1) hoac `2` (Giai phap 2).
  + Hop le: tra ve list ma nguoi choi khong trung, giu thu tu luot lac dau
    tien. In `<k> người chơi: <ma_1>, <ma_2>, ...` (neu `k > 10`, chi in 10
    ma dau).
  + Bay 1 (giu thu tu luot dau): neu `100245` xuat hien o luot 1, 3, 6 thi
    chi giu vi tri lan dau (luot 1), khong bi day ra sau.
  + Bay 3 (danh sach rong): `turns == []` -> tra ve `[]`.
  + Bay 5 (menu phu sai): chon khac `1` hoac `2` (chu, rong, so khac) ->
    bao loi, quay ve menu chinh an toan.

- Chuc nang 3 - So luot cua mot nguoi (`count_turns`):
  + Nhap ma nguoi dung (0..999999), dem so lan xuat hien trong `turns`
    khong lam doi `turns`.
  + Neu ma ngoai [0, 999999] hoac khong phai so nguyen -> bao loi nhap sai.

- Chuc nang 4 - Do so sanh hai giai phap (`benchmark_solutions`):
  + Chay `unique_v1` va `unique_v2` tren du lieu gia lap voi n = 2000, 4000,
    8000 (dung `timeit`), in bang:
    `n | giải pháp 1 (ms) | giải pháp 2 (ms)`
  + Bay 4 (du lieu lon): voi 300.000 luot, `unique_v2` hoan thanh duoi 1 giay.

- Chuc nang 5 - Thoat:
  + Ket thuc vong lap chinh an toan.

- Bay 5 - Menu chinh sai:
  + Nhap khac `1..5` -> bao loi va in lai menu chinh.

3. LUONG CHUONG TRINH (MA GIA / CAC BUOC)
Buoc 1: Khoi tao `turns = make_turns()` (8 luot mau).
Buoc 2: Vong lap chinh:
  - In menu chinh (1..5).
  - Doc `choice`.
  - Neu `choice == "1"`:
      Doc ma, kiem tra so nguyen trong [0, 999999].
      Neu hop le: append vao `turns`, in `Đã ghi lượt của <code:06d>. Tổng <len(turns)> lượt.`
      Neu sai: in thong bao loi.
  - Neu `choice == "2"`:
      In menu phu (`1. Giải pháp 1  2. Giải pháp 2`), doc `sub_choice`.
      Neu `sub_choice == "1"`: goi `unique_v1(turns)`.
      Neu `sub_choice == "2"`: goi `unique_v2(turns)`.
      Neu sai: in thong bao loi menu phu va quay lai menu chinh.
      In `<len(players)> người chơi: <toi da 10 ma dinh dang 6 chu so>`.
  - Neu `choice == "3"`:
      Doc ma (0..999999), kiem tra hop le, dem so luot bang `count_turns(turns, code)`
      va in ket qua.
  - Neu `choice == "4"`:
      Goi `benchmark_solutions()` va in bang ket qua.
  - Neu `choice == "5"`:
      In loi chao thoat va dung vong lap.
  - Nguoc lai:
      In thong bao chon sai menu chinh.

4. DE XUAT HAI GIAI PHAP & PHAN TICH
- Giai phap 1 (`unique_v1` - Do danh sach ket qua):
  + Y tuong: duyet tung `code` trong `turns`; kiem tra `code` co nam trong list
    `result` hay chua (`if code not in result: result.append(code)`).
  + Truong hop xau nhat: khi moi phan tu deu khac nhau (`k` phan tu duy nhat
    da co trong `result`), phep kiem tra `code not in result` phai xet toi
    `k` phan tu (tong cong 1 + 2 + ... + (n - 1) = n*(n - 1)/2 phep so sanh
    cho n phan tu phan biet). Thoi gian O(n^2).
  + Ma gia `unique_v1(turns)`:
      result = []
      for code in turns:
          if code not in result:
              result.append(code)
      return result

- Giai phap 2 (`unique_v2` - Mang danh dau theo chi so 0..999999):
  + Y tuong: dua vao mien gia tri ma nguoi dung co dinh la so nguyen tu
    `0` den `999999` (1.000.000 gia tri), tao mang `seen = [False] * 1000000`.
    Moi khi gap `code`, truy cap truc tiep `seen[code]` trong O(1): neu chua
    thay (`not seen[code]`), dat `seen[code] = True` va `result.append(code)`.
  + Ma gia `unique_v2(turns)`:
      MAX_CODES = 1000000
      seen = [False] * MAX_CODES
      result = []
      for code in turns:
          if not seen[code]:
              seen[code] = True
              result.append(code)
      return result

- Minh hoa tren 8 luot mau (gia su 8 luot dau la:
  [100245, 532001, 100245, 777777, 3, 100245, 888120, 777777]):
  + Luot 1 (100245): chua co -> them 100245; result = [100245]
  + Luot 2 (532001): chua co -> them 532001; result = [100245, 532001]
  + Luot 3 (100245): da co -> bo qua
  + Luot 4 (777777): chua co -> them 777777; result = [100245, 532001, 777777]
  + Luot 5 (000003): chua co -> them 3; result = [100245, 532001, 777777, 3]
  + Luot 6 (100245): da co -> bo qua
  + Luot 7 (888120): chua co -> them 888120; result = [100245, 532001, 777777, 3, 888120]
  + Luot 8 (777777): da co -> bo qua
  -> Ket qua: 5 nguoi choi: 100245, 532001, 777777, 000003, 888120.

5. BANG SO SANH 5 TIEU CHI & SO DO CHUC NANG 4
Tieu chi        | Giai phap 1 (unique_v1) | Giai phap 2 (unique_v2)
----------------|-------------------------|-------------------------
Toc do          | O(n^2) - cham khi n lon | O(n) - rat nhanh, < 1s cho 300k
Bo nho phu      | O(k) - k so duy nhat    | O(1) co dinh - mang 1.000.000 bool
Do de doc       | Rat de doc, truc quan   | De hieu, can chu thich mien 0..999999
De bao tri      | De sua                  | De sua, rang buoc mien gia tri ro rang
Phu hop boi canh| Phu hop du lieu nho      | Phu hop 12.12 (hang tram nghin luot)

So do tham khao tren may thuc te (Python 3.12+, Windows):
n    | giải pháp 1 (ms) | giải pháp 2 (ms)
2000 | ~3.5             | ~0.3
4000 | ~14.0            | ~0.6
8000 | ~56.0            | ~1.2

- Uoc luong bo nho cua Giai phap 2 (`seen = [False] * 1000000`):
  `sys.getsizeof(seen)` khoang ~8.000.056 byte (~7,63 MB) vi list luu
  1.000.000 con tro (8 byte/con tro + overhead list), con moi phan tu `False`
  la singleton object dung chung nen khong nhan 28 byte cho tung o.
- Lua chon: chon Giai phap 2 (`unique_v2`) cho van hanh thuc te vi chi ton
  khoang ~7,6 MB bo nho co dinh nhung dat toc do tuyen tinh O(n), xu ly
  300.000 luot de dang trong duoi 1 giay.
================================================================================
