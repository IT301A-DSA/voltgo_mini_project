"""Phần 2 (AI-1): điều phối hai hàng chờ (ưu tiên, thường) của một trạm sạc."""
from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 20
TOI_DA_UU_TIEN_LIEN_TIEP = 3
SO_XE_GAN_DAY = 5


def chuan_hoa_bien_so(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, viết hoa. Hợp lệ khi có dạng 2 chữ số, 1 chữ cái, dấu -,
    3 chữ số, dấu ., 2 chữ số (ví dụ 51K-123.45). Sai báo ValueError("Biển số không hợp lệ")."""
    if not isinstance(text, str):
        raise ValueError("Biển số không hợp lệ")
    bs = text.strip().upper()
    ok = (len(bs) == 10 and bs[:2].isascii() and bs[:2].isdigit()
          and bs[2].isalpha() and bs[2].isascii() and bs[3] == "-"
          and bs[4:7].isascii() and bs[4:7].isdigit()
          and bs[7] == "." and bs[8:].isascii() and bs[8:].isdigit())
    if not ok:
        raise ValueError("Biển số không hợp lệ")
    return bs


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0
        self.gan_day = deque(maxlen=SO_XE_GAN_DAY)

    def xe_den(self, bien_so_text, pin_text):
        """Xếp xe vào hàng..."""
        bs = chuan_hoa_bien_so(bien_so_text)
        if isinstance(pin_text, bool) or isinstance(pin_text, float):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        try:
            pin = int(pin_text)
        except (ValueError, TypeError):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if pin < 0 or pin > 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if bs in self.hang_uu_tien.to_list() or bs in self.hang_thuong.to_list():
            raise ValueError("Xe đã có trong hàng chờ")
        if pin < NGUONG_UU_TIEN:
            self.hang_uu_tien.enqueue(bs)
            return ("uu_tien", bs)
        self.hang_thuong.enqueue(bs)
        return ("thuong", bs)

    def goi_xe(self):
        """Gọi xe tiếp theo vào trụ sạc..."""
        uu_tien_co = not self.hang_uu_tien.is_empty()
        thuong_co = not self.hang_thuong.is_empty()
        if not uu_tien_co and not thuong_co:
            return None
        chon_uu_tien = False
        if uu_tien_co and thuong_co:
            if self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP:
                chon_uu_tien = False
            else:
                chon_uu_tien = True
        elif uu_tien_co:
            chon_uu_tien = True
        else:
            chon_uu_tien = False

        if chon_uu_tien:
            bs = self.hang_uu_tien.dequeue()
            self._lien_tiep += 1
        else:
            bs = self.hang_thuong.dequeue()
            self._lien_tiep = 0
        self.gan_day.append(bs)
        return bs

    def roi_hang(self, bien_so_text):
        """Xe rời hàng chờ..."""
        bs = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bs):
            return True
        if self.hang_thuong.roi_hang(bs):
            return True
        return False

    def so_xe_cho(self):
        """Trả về (số xe hàng ưu tiên, số xe hàng thường)."""
        return (self.hang_uu_tien.size(), self.hang_thuong.size())