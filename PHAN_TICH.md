# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:**
- **Lớp:**
- **Link repository:** https://github.com/qu04nh-personal-projects/galaxy-vault
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel(R) Core(TM) Ultra 9 275HX; Microsoft Windows 11 Home; Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue (danh sách liên kết) | enqueue/dequeue O(1), xem đầu O(1) | Truy cập FIFO, thêm/xóa ở hai đầu | Mảng/list vì pop(0) phải dịch phần tử còn lại |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và bộ đếm `_lien_tiep` | Gọi xe O(1) | Ưu tiên trước nhưng tối đa 3 lượt liên tiếp | Hàng duy nhất khó bảo đảm tách hai loại xe và luân phiên |
| Xe rời hàng chờ (FR-07) | Duyệt LinkedQueue | O(n) | Tìm và bỏ một node bất kỳ trong hàng | Dequeue rồi tìm lại làm đảo trật tự và phức tạp hơn |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | LinkedStack cho lịch sử; list lưu thứ tự lịch | push/pop O(1) | Ngăn xếp nắm thao tác gần nhất | Hai list chỉ số không hỗ trợ trực tiếp ngăn xếp |
| Danh sách 5 xe vừa gọi (FR-06) | deque với `maxlen=5` | append O(1), tự loại phần tử cũ | Giữ đúng 5 xe gần đây | List thường phải chèn/xóa hoặc cắt kích thước |
| Tính tiền theo bậc (FR-08) | Đệ quy trên bảng giá | O(k), k là số bậc | Mô tả trực tiếp cách tính từng phần kWh theo bậc | Vòng lặp bị yêu cầu bài loại bỏ |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Tạo node mới, cập nhật tail và kích thước; không duyệt |
| LinkedQueue.dequeue | O(1) | Cập nhật head và tail trực tiếp |
| LinkedQueue.roi_hang | O(n) | Có thể duyệt từ head tới vị trí xe cần bỏ |
| LichSac.huy_lich | O(n) | `index()` và `remove()` duyệt danh sách để tìm/xóa |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | `insert()` hoặc `remove()` có thể dịch phần tử trong list |
| TramSac.xe_den | O(n) | Chuyển cả hai hàng sang list để kiểm tra trùng biển số |
| TramSac.goi_xe | O(1) | Dequeue trực tiếp ở đầu LinkedQueue và append vào deque |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
  n | list.pop(0) | LinkedQueue | deque
1000 |         0.1 ms |         0.1 ms |       0.0 ms
2000 |         3.1 ms |         0.2 ms |       0.0 ms
4000 |        13.7 ms |         0.3 ms |       0.1 ms

```

Nhận xét: `list.pop(0)` tăng rất mạnh vì mỗi lần lấy đầu phải dịch các phần tử còn lại, nên có độ phức tạp O(n). LinkedQueue dao động khoảng 0.1-0.3 ms và deque khoảng 0.0-0.1 ms; cả hai phù hợp phép lấy phần tử ở đầu. Số đo có dao động vì n nhỏ và máy chạy nhiều tác vụ. Với VoltGo, nên dùng LinkedQueue như yêu cầu bài hoặc `deque` trong thư viện; cả hai tránh chi phí dịch phần tử của list.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt một lần và cộng `kwh` của mọi phiên |
| ai_bo_phien_xong | Sai | O(n) nhưng thay đổi input | Dùng `remove()` trong vòng lặp nên bỏ sót phần tử và làm thay đổi danh sách |
| ai_dem_luot | Đúng | O(n²) | Với mỗi phần tử, `not in` và `count()` quét lại danh sách |
