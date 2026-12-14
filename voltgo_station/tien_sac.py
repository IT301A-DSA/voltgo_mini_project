"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce()."""
    if isinstance(kwh, bool) or not isinstance(kwh, int) or kwh < 0:
        raise ValueError("Số kWh phải là số nguyên không âm")
    if not bang_gia:
        return 0
    so_kwh_bac, don_gia = bang_gia[0]
    if kwh <= 0:
        return 0
    if so_kwh_bac is None:
        return kwh * don_gia
    phan_trong_bac = min(kwh, so_kwh_bac)
    return phan_trong_bac * don_gia + tien_sac(kwh - phan_trong_bac, bang_gia[1:])


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"