# Tiến độ SEO theo báo cáo 12/2026

Báo cáo: `/Users/nals_macbook_116/Desktop/smart_report/bao-cao-seo-tretruc-2026-12/` (khám ngày 01/12/2026, số liệu Search Console 23/09–29/11/2026).
Vấn đề chính của báo cáo: lượt nhấp từ Google giảm 33% (323 → 216), 84% phần giảm từ 4 trang, nguyên nhân khả năng cao là nhiều bài cùng chủ đề tranh nhau.
Tiến độ đợt trước (theo báo cáo 23/09/2026): `tien-do-seo.md`.

## Lộ trình (mục 9 báo cáo)

Tuần 1–2:
- [ ] Tạm dừng đăng bài mới trùng chủ đề với bài đang top
- [ ] Gộp các bài tranh nhau (301), duyệt từng cặp
  - [x] "Thi công nhà chòi tre trọn gói, giá rẻ" → bài Smart content "Thi công nhà tre, chòi tre trọn gói" (Ngày 1)
  - [x] "Cách xử lý chống mối mọt cho tre từ A đến Z" → /tin-tuc/xu-ly-tre-chong-moi-mot/ (Ngày 1)
  - [x] "Tre Việt Building đơn vị thi công nhà tre trúc… 2026" + "Nhà tre là gì? Đơn vị thi công nhà tre…" → bài Smart content nhà tre, chòi tre (Ngày 1)
- [x] Khôi phục trang cây tre luồng (/san-pham/cay-tre-luong-xu-ly-chat-luong-so-1/) (Ngày 1)
- [x] 4 chuyển hướng 301 cho URL cũ đang 404, sitemap ghi đúng ngày sửa, sửa 2 sản phẩm lỗi dữ liệu cấu trúc (Ngày 1)

Tuần 2–6:
- [ ] Gom cụm khoảng 20 bài mành tre, rèm trúc
- [ ] Liên kết nội bộ về trang dịch vụ (15 trang chủ lực đang 0 link trong nội dung, /du-an/thi-cong-tre-truc/)
- [ ] Viết lại tiêu đề, mô tả 6 trang CTR thấp (mục 5.3), từng trang khi Đại ca duyệt

Tháng 2–3:
- [ ] Google Business Profile
- [ ] Video
- [ ] Liên kết từ website khác

## Nhật ký

1. **Ngày 1 (01/12/2026)**: Gộp bài trùng chủ đề "nhà chòi tre" (báo cáo mục 6.1, 9.1). Đại ca chốt lấy bài Smart content làm đích
   - Bài `/tin-tuc/thi-cong-nha-choi-tre-tron-goi-gia-re-tai-tre-viet-building/` (đăng qua CMS 24/10, 4 lượt nhấp từ Google) tranh từ khoá "thi công nhà tre", "chòi tre" với bài Smart content `/tin-tuc/thi-cong-nha-tre-choi-tre-tron-goi/` (19 lượt nhấp, vị trí 5,9 cho "thi công nhà tre")
   - Chép 2 phần riêng của bài cũ vào khối Câu hỏi thường gặp của bài Smart content: "Nhà chòi tre là gì?" (câu 1) và "Thi công nhà chòi tre giá bao nhiêu?" (câu 5), các câu còn lại đánh số lại 1–8. Không đổi title, description, H1, URL của bài Smart content
   - Xoá bài cũ khỏi `data/` (build tự dọn trang), 301 cả 2 dạng URL (có/không "/") về bài Smart content. Ảnh bài cũ vẫn giữ trong `html/images/tin-tuc/<slug>/`
   - Danh sách tin tức bớt 1 bài nên còn 11 trang: 301 `/tin-tuc/page/12/` → `/tin-tuc/page/11/`. 24 trang bài khác chỉ đổi 1 dòng trong sidebar "bài mới"
   - Đã thử bằng `wrangler dev` và trên site thật: 301 đúng, trang đích 200. Đại ca đã purge cache Cloudflare cho URL cũ + sitemap
   - Đã yêu cầu lập chỉ mục bài đích trong Search Console (01/12/2026)
   - Theo dõi: sau 2 tuần (15/12/2026) so sánh lượt hiển thị, vị trí của bài đích cho "thi công nhà tre", "chòi tre", "nhà tre"
   - Sửa kỹ thuật (báo cáo mục 7.2, 8.2), không đổi chữ hiển thị trên trang nào:
     - `_redirects`: 301 cho 4 URL cũ Search Console báo 404 (mỗi URL 2 dạng có/không "/"): `/du-an/op-tre-truc-trang-tri-nha-hang-heo-met-tan-binh/` → `/du-an/op-tre-truc-nha-hang-heo-met-tan-binh/`, `/san-pham/cay-luong` → `/san-pham/cay-tre-luong-xu-ly-chat-luong-so-1/`, `/tin-tuc/manh-tre-truc` → `/san-pham/manh-tre-truc-trang-tri/`, `/tu-khoa/tre-tam-vong/` → `/san-pham/cay-tre-tam-vong-da-qua-xu-ly-so-1/`
     - Dữ liệu cấu trúc sản phẩm chưa có giá ("Giá bán: Liên hệ"): Chòi Tre, Nhà Bungalow Tre (danh mục thi công) đổi `Product` → `Service` (Search Console báo lỗi thiếu "offers"); Cây tre luồng (/san-pham/cay-tre-luong/), Mái lá guộc bỏ khối `Product` (không đủ điều kiện khi thiếu giá). 7 sản phẩm có giá giữ nguyên từng byte
     - Sitemap `lastmod` lấy ngày commit git cuối cùng của file nguồn (data/…/detail.json, content/…html, html/<trang tĩnh>/index.html), bỏ qua commit chuyển trang cũ 30/09. Trước đây trang chủ và danh mục kẹt 06/09, bài sửa bằng script (19/10, 25/10) không đổi ngày. 128/157 URL đổi ngày, không URL nào lùi ngày
     - Đã thử bằng `wrangler dev`: 4 URL cũ trả 301 đúng đích
   - Khôi phục trang cây tre luồng (báo cáo mục 6.3), Đại ca duyệt: gộp 2 trang sản phẩm trùng chủ đề, lấy trang cũ làm đích
     - `/san-pham/cay-tre-luong-xu-ly-chat-luong-so-1/` (đích): trước 28/10 có 22 lượt nhấp, vị trí 7,5, có giá 28.500 ₫; sau 28/10 tụt vị trí 18,4
     - `/san-pham/cay-tre-luong/` (tạo qua CMS 20/09, cùng chủ đề, tiêu đề gần như trùng): xoá khỏi `data/`, 301 cả 2 dạng URL về trang đích
     - Chép 3 phần trang đích chưa có: "Đặc điểm nhận biết cây tre luồng", "Đặc tính sinh học và sinh thái học", "Kỹ thuật trồng, khai thác và xử lý tre luồng" (3 ảnh chuyển sang WebP, khoảng 1 MB → 64 đến 97 KB, có width/height), thêm link sang bài quy trình xử lý tre luồng. Bảng giá 2 trang giống nhau nên giữ bảng cũ
     - Sửa chữ trên trang đích: tiêu đề mục đang là cả đoạn văn ("còn gọi là cây luồng…") → đoạn văn thường; "tai" → "tại"; đoạn mở đầu "là nguyên liệu…" → "Cây tre luồng là nguyên liệu…". KHÔNG đổi title, mô tả, H1, URL
     - Link trong 2 bài Smart content (quy trình xử lý tre luồng, cây le rừng) đổi từ `/san-pham/cay-tre-luong/` sang trang đích. Danh sách sản phẩm còn 10 (sidebar, /cua-hang/, /nguyen-lieu-tre-truc/ hiện trang đích thay cho trang bị gộp)
     - Đã thử bằng `wrangler dev`: 301 đúng
   - Gộp bài chống mối mọt (báo cáo mục 6.1), Đại ca duyệt: đích là bài đang top `/tin-tuc/xu-ly-tre-chong-moi-mot/` (75 → 45 lượt nhấp, vị trí 4,4)
     - Bài `/tin-tuc/cach-xu-ly-chong-moi-mot-cho-tre-tu-a-z-chuan-ky-thuat/` (đăng qua CMS 24/10, 2 lượt nhấp): xoá khỏi `data/`, 301 cả 2 dạng URL về bài đích
     - Chèn vào bài đích (sau đoạn mở đầu) 2 phần bài đích chưa có: "Cây tre có bị mối mọt không?" và "Lợi ích của việc xử lý chống mối mọt cho tre" (5 mục nhỏ), 2 ảnh WebP có width/height, sửa lỗi chữ "tránh khói" → "tránh khỏi". Bài đích CHỈ thêm dòng, không dòng nào bị sửa/xoá: title, mô tả, H1, URL, ngày giữ nguyên (không đổi `updated_at` để bài không nhảy lên đầu danh sách)
     - Link trong bài Smart content "Quy trình xử lý tre luồng" đổi sang bài đích
     - Đã thử bằng `wrangler dev`: 301 đúng
   - Search Console: yêu cầu lập chỉ mục `/san-pham/cay-tre-luong-xu-ly-chat-luong-so-1/` và `/tin-tuc/xu-ly-tre-chong-moi-mot/`; bấm "Validate fix" lỗi Product snippets (Chòi Tre, Nhà Bungalow Tre), Google bắt đầu kiểm tra 01/12/2026
   - Lưu ý: trang cây tre luồng có `updated_at` mới nên đứng đầu danh sách "sản phẩm mới" ở sidebar
   - Gộp 2 bài "đơn vị thi công nhà tre" (báo cáo mục 6.1), Đại ca duyệt: đích là bài Smart content `/tin-tuc/thi-cong-nha-tre-choi-tre-tron-goi/` (19 lượt nhấp 23/09–29/11, mạnh nhất cho "thi công nhà tre"), cùng ý định tìm kiếm "đơn vị thi công nhà tre trọn gói"
     - `/tin-tuc/don-vi-thi-cong-nha-tre-tron-goi-uy-tin-chuyen-nghiep/` (CMS 07/10, 1 lượt nhấp / 43 hiển thị) và `/tin-tuc/tre-viet-building-don-vi-thi-cong-nha-tre-truc-chuyen-nghiep-tron-goi-2026/` (CMS 24/10, 0 / 13): xoá khỏi `data/`, 301 cả 4 dạng URL về bài đích
     - FAQ bài đích thêm "Nhà tre là gì?" (câu 1) và "Nhà tre có ưu và nhược điểm gì?" (câu 3), lấy chữ từ bài cũ rút gọn; FAQ còn lại đánh số lại 1–10. Các phần quy trình, lý do chọn, ưu điểm của bài "…2026" bài đích đã có nên không chép
     - CSS `blocks.css`: thêm khoảng cách cho đoạn sau danh sách trong FAQ (`.tv-faq-a ul+p`)
     - Đã thử bằng `wrangler dev`: 301 đúng
