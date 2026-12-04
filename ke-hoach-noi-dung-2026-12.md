# Kế hoạch viết bài tretruc.com.vn: 08/12/2026 – 02/01/2027

Lập 04/12/2026 theo skill check-seo mục 9 (`references/content-plan.md`). Số liệu: Search Console 08/10–02/12/2026, khám bổ sung 04/12.

## Nguyên tắc tháng này
- **2 lượt/tuần, Thứ 3 và Thứ 6.** 8 lượt: 4 bài mới, 2 bài công trình thật, 2 cập nhật trang cũ.
- **Không đăng bài nào ngoài kế hoạch**, kể cả qua CMS. Bài phát sinh phải chạy `topic_check.py` trước, kết quả "ĐÃ CÓ" thì không đăng.
- Không đụng chủ đề đang chờ đo: tầm vông (đến 04/01), tre luồng, chống mối mọt, nhà tre chòi tre (đến 15/12), cây nứa (xét 09/12).
- Mỗi bài: ít nhất 1 link sang trang kiếm tiền (`/tin-tuc/thi-cong-nha-tre-choi-tre-tron-goi/`, `/san-pham/choi-tre/`, `/san-pham/nha-tre/`, báo giá); 2 bài cũ cùng cụm thêm link tới bài mới.
- Ngày đăng: build + push, kiểm site thật, yêu cầu lập chỉ mục, ghi sổ `tien-do-seo-2026-12.md`.

## Lịch

| Ngày | Loại | Chủ đề / trang | Vì sao (số liệu) | Kiểm trùng | Cần Đại ca |
|---|---|---|---|---|---|
| T3 08/12 | Cập nhật | `/tin-tuc/cay-tre-lo-o/`: mở bài trả lời "Lồ ô là gì", nhận biết, so với tre/luồng, ứng dụng, ảnh thật | "lồ ô là gì" vị trí 46,9 | ĐÃ CÓ → cập nhật, giữ URL | Ảnh lồ ô ở xưởng (nếu có) |
| T6 11/12 | Mới (trang trụ) | "Phân biệt tre, trúc, nứa, luồng, tầm vông, lồ ô, le": bảng so sánh, link tới từng bài vật liệu | "tre nứa" 278, "cây nứa là cây gì" 156, "tre mạnh tông" 111 hiển thị/28 ngày (đã mất); site chưa có trang so sánh để chia link cho cụm vật liệu | TRỐNG (0,28) | Duyệt sau khi xem cây nứa 09/12 |
| T3 15/12 | Công trình thật #1 | Một chòi tre / nhà tre đã làm: địa điểm, kích thước, vật liệu, thời gian, chi phí khoảng, 8–15 ảnh thật | Top 10 "thi công nhà tre" toàn trang dịch vụ/dự án; khối Video và Hình ảnh trên SERP | Mục du-an, tên công trình riêng | **Gửi ảnh + thông tin trước 12/12** |
| T6 18/12 | Mới (câu hỏi) | "Nhà tre có bền không? Tuổi thọ nhà tre, chòi tre và cách giữ bền" | Câu hỏi trước khi thuê; dẫn sang trang thi công. Chưa có số GSC: kiểm gợi ý Google trước khi viết | GẦN (0,57, `/du-an/thi-cong-nha-tre` nói ưu điểm): ý định khác, link qua lại | Số năm thực tế công trình cũ của bên mình |
| T3 22/12 | Mới (câu hỏi) | "Cách xử lý tre bị mốc và bảo quản tre không mốc" | "cách xử lý tre không bị mốc" vị trí 31,5; "cách bảo quản tre" vị trí 25,3 | GẦN (0,5, chống mối mọt): mốc khác mối, link qua lại; đăng sau mốc đo 15/12 | Cách xưởng đang chống mốc |
| T6 25/12 | Cập nhật | `/san-pham/choi-tre/`: thêm kích thước phổ biến, mẫu mái, thời gian thi công, câu hỏi thường gặp | Trang kiếm tiền; "kích thước chòi tre" chưa có trang (TRỐNG 0,2) → đưa vào trang bán chứ không viết blog | Cập nhật, không đổi title/H1 | Kích thước, khoảng giá thật |
| T3 29/12 | Công trình thật #2 | Công trình khác (quán cafe, homestay, ốp trần…) cùng khuôn #1; nếu có video thì nhúng | ≥ 1 bài công trình/tháng; site có ảnh logo Tre Việt thật | Mục du-an | **Gửi ảnh + thông tin trước 26/12** |
| T7 02/01 | Cập nhật | `/du-an/1-cay-tre-gia-bao-nhieu-mua-tre-o-dau/`: mục "Mua tre ở đâu TP.HCM" (địa chỉ, xưởng Đồng Nai, giờ nhận hàng, bản đồ) | "mua tre ở đâu tphcm" 18 hiển thị, vị trí 19,8 | GẦN → cập nhật trang có sẵn | Xác nhận địa chỉ, có nhận đơn lẻ không (dời từ 01/01 do nghỉ lễ) |

## Không viết tháng này (và lý do)
- Bài mới về tầm vông, tre luồng, cây nứa, chống mối mọt, "thi công nhà tre": đã có trang, đang chờ đo.
- "Gậy tầm vông là gì" (vị trí 20,6): ĐÃ CÓ 4 trang tầm vông → thêm 1 đoạn vào `/tin-tuc/tac-dung-cua-cay-tam-vong-…/` sau 04/01.
- "So sánh mái lá dừa, lá guộc": cụm mái lá đang ở nhóm C, chờ gộp xong.
- Bài "Đơn vị thi công … tại <tỉnh>", "Top 5 xu hướng…": Google bỏ qua phần lớn bài kiểu này.

## Mốc đo mỗi bài
+3 ngày: đã lập chỉ mục chưa · +2 tuần: hiển thị, vị trí, trang cũ cùng cụm có tụt không (tụt > 5 bậc thì gộp) · +4 tuần: nhấp, bấm gọi/Zalo (cần GA4 đo sự kiện).

## Trạng thái
| Ngày | Trạng thái |
|---|---|
| 08/12 | Chưa làm |
| 11/12 | Chưa làm |
| 15/12 | Chờ ảnh |
| 18/12 | Chưa làm |
| 22/12 | Chưa làm |
| 25/12 | Chờ số liệu |
| 29/12 | Chờ ảnh |
| 02/01 | Chưa làm |
