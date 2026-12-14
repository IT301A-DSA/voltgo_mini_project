"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    return ", ".join(ds) if ds else "trống"


def main():
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            break
        print()
        try:
            if chon == "1":
                bs = input("Biển số: ")
                pin = input("Pin (%): ")
                loai, bs_chuan = tram.xe_den(bs, pin)
                if loai == "uu_tien":
                    print(f"Đã xếp {bs_chuan} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bs_chuan} vào hàng thường.")
            elif chon == "2":
                bs = tram.goi_xe()
                if bs is None:
                    print("Không có xe nào trong hàng chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")
            elif chon == "3":
                bs = input("Biển số: ")
                if tram.roi_hang(bs):
                    print(f"Đã cho xe {chuan_hoa_bien_so(bs)} rời hàng chờ.")
                else:
                    print(f"Không tìm thấy xe {chuan_hoa_bien_so(bs)} trong hàng chờ.")
            elif chon == "4":
                ut, th = tram.so_xe_cho()
                print(f"Ưu tiên ({ut}): {noi(tram.hang_uu_tien.to_list())}")
                print(f"Thường ({th}): {noi(tram.hang_thuong.to_list())}")
            elif chon == "5":
                bs = input("Biển số: ")
                bs = chuan_hoa_bien_so(bs)
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
            elif chon == "6":
                bs = input("Biển số: ")
                bs = chuan_hoa_bien_so(bs)
                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print(f"Không tìm thấy lịch của {bs}.")
            elif chon == "7":
                bs = lich.hoan_tac()
                if bs is None:
                    print("Không có thao tác nào để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "8":
                bs = lich.lam_lai()
                if bs is None:
                    print("Không có thao tác nào để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")
            elif chon == "9":
                kwh = int(input("Số kWh: "))
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
            elif chon == "10":
                cac_n = [1000, 2000, 4000]
                ket_qua = do_goi_het(cac_n)
                print(f"{'n':>6} | {'list.pop(0)':>12} | {'LinkedQueue':>12} | {'deque':>12}")
                for n, a, b, c in ket_qua:
                    print(f"{n:>6} | {a:>10} ms | {b:>10} ms | {c:>10} ms")
            elif chon == "0":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as e:
            print(f"Lỗi: {e}")
        except Exception as e:
            print(f"Lỗi: {e}")
        print()
        # In lại menu sau mỗi lượt (trừ khi thoát) — nhưng test không yêu cầu
        # print(MENU)  # bỏ để tránh in nhiều lần


if __name__ == "__main__":
    main()