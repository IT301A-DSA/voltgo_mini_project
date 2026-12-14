import pytest

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac, chuan_hoa_bien_so
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong


def test_hang_doi_roi_phan_tu_cuoi():
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    assert q.roi_hang("B") is True
    assert q.tail.value == "A"
    assert q.dequeue() == "A"
    assert q.tail is None


def test_ngan_xep_rong_bao_loi():
    s = LinkedStack()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.peek()
    s.push(1)
    s.clear()
    assert s.is_empty()
    assert s.size() == 0


def test_lich_hoan_tac_huy_tai_vi_tri_cu():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")
    lich.huy_lich("51K-222.22")
    lich.hoan_tac()
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]


@pytest.mark.parametrize("text", [None, "", "51K-123.4", "51K 123.45", "51K-１２３.45"])
def test_bien_so_khong_hop_le(text):
    with pytest.raises(ValueError, match="Biển số không hợp lệ"):
        chuan_hoa_bien_so(text)


def test_tram_uu_tien_toi_da_ba_lien_tiep():
    tram = TramSac()
    for i in range(3):
        tram.xe_den(f"51K-{i:03d}.45", "10")
    tram.xe_den("30A-111.22", "80")
    assert tram.goi_xe() == "51K-000.45"
    assert tram.goi_xe() == "51K-001.45"
    assert tram.goi_xe() == "51K-002.45"
    assert tram.goi_xe() == "30A-111.22"


@pytest.mark.parametrize("kwh", [-1, 1.5, True, "35"])
def test_tien_sac_du_lieu_khong_hop_le(kwh):
    with pytest.raises(ValueError):
        tien_sac(kwh)


def test_bo_phien_xong_khong_lam_thay_doi_dau_vao():
    ds = [
        {"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"},
        {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "dang_sac"},
        {"bien_so": "51K-333.33", "kwh": 30, "trang_thai": "loi"},
    ]
    ket_qua = bo_phien_xong(ds)
    assert ket_qua == [ds[1], ds[2]]
    assert ket_qua is not ds
    assert len(ds) == 3
