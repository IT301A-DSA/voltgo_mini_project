# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | GitHub Copilot (VS Code) | Không có link chia sẻ công khai | Hoàn thiện mã, phát hiện biên, viết test và hoàn chỉnh tài liệu |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"kwh":10},{"kwh":20}] -> 30` | Tính đúng tổng và không làm thay đổi dữ liệu |
| ai_bo_phien_xong | Sửa | Hai phiên xong liên tiếp làm hàm gốc bỏ sót một phần tử và đổi input | Viết `bo_phien_xong` tạo list mới bằng một lượt duyệt |
| ai_dem_luot | Giữ; có thể tối ưu sau | `["51K","30A","51K"] -> [("51K",2),("30A",1)]` | Kết quả và thứ tự xuất hiện đầu tiên đúng, nhưng độ phức tạp hiện tại O(n²) |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Hàm `ai_bo_phien_xong` dùng `remove()` trong vòng lặp `for phien in ds_phien`. Khi hai phiên xong đứng liên tiếp, vòng lặp duyệt nhảy qua phần tử kế tiếp và còn thay đổi danh sách đầu vào. Tôi phát hiện bằng test hai dict có trạng thái `"xong"` rồi một dict `"dang_sac"`: kết quả gốc còn giữ sai phiên. Bản sửa dùng list comprehension, duyệt đúng một lần và không đổi `ds_phien`.
