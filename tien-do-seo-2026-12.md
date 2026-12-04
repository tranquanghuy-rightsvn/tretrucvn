# Tiến độ SEO theo báo cáo 12/2026

Báo cáo: `/Users/nals_macbook_116/Desktop/smart_report/bao-cao-seo-tretruc-2026-12/` (khám ngày 01/12/2026, số liệu Search Console 23/09–29/11/2026).
Vấn đề chính của báo cáo: lượt nhấp từ Google giảm 33% (323 → 216), 84% phần giảm từ 4 trang, nguyên nhân khả năng cao là nhiều bài cùng chủ đề tranh nhau.
Đợt trước (báo cáo 23/09/2026) đã lưu trữ, HẾT HIỆU LỰC: `_luu-tru/dot-seo-09-2026/` (chỉ để tra lịch sử).

## Tiếp tục ở phiên mới (đọc trước tiên)
- Kế hoạch viết bài 08/12–02/01: `ke-hoach-noi-dung-2026-12.md` (2 lượt/tuần, T3 + T6; không đăng bài ngoài kế hoạch).
- Ngày 3 (04/12/2026): gộp cụm tầm vông (3 bài) + 2 link từ cây le rừng sang trang thi công; xem "Sổ theo dõi Ngày 3".
- Ngày 2 (02/12/2026): tiêu đề trang cây nứa + sửa kỹ thuật (kích thước ảnh, NO_LCP trang chủ, 2 H1, cache CSS); xem "Sổ theo dõi Ngày 2".
- Trạng thái đến hết 01/12/2026: xong Ngày 1 (4 đợt: gộp bài trùng nhà tre/chòi tre, cây tre luồng, chống mối mọt; nhóm A 5 bài chép; nhóm B 41 bài mành/rèm → 7 trụ; đồng bộ giá mành 210–230k). Sitemap 107 URL, tin tức 62 bài. Commit cuối: xem `git log` (các commit "SEO 12/2026 ngày 1…")
- Việc tiếp theo theo lịch: kiểm tra mốc **+1 ngày 02/12, +3 ngày 04/12, +1 tuần 08/12, +1 tháng 01/01/2027** cho từng đợt (checklist ở các mục "Sổ theo dõi…" bên dưới). Mỗi lần check: đo lại → ghi vào "Kết quả theo dõi" → rồi mới sửa tiếp
- Nhóm C (để sau mốc 15/12, khi có số liệu Ngày 1; mỗi cặp cần Đại ca duyệt):
  - Báo giá nhà tre trúc: /tin-tuc/bao-gia-thi-cong-nha-tre-truc/ (33 nhấp/68 ngày), /tin-tuc/bao-gia-thi-cong-nha-tre-truc-chuyen-nghiep/ (31 nhấp), /tin-tuc/bao-gia-thi-cong-nha-tre-truc-tai-lam-dong/ (chưa index), /du-an/bao-gia-dich-vu-thi-cong-nha-tre/ (6 nhấp, từng top). 2 bài đầu đang mang khách, là trang chuyển đổi → làm cẩn thận nhất
  - Mái lá guột dự án: /du-an/quy-trinh-thi-cong-lop-mai-la-guot/, /du-an/thi-cong-lop-mai-la-guot/, /tin-tuc/mai-la-guot-giai-phap-cho-khong-gian-song-xanh-va-hien-dai/ (3 nhấp) so với đích /san-pham/thi-cong-lop-mai-la-lop-guoc/
  - [ĐÃ GỘP Ngày 3, 04/12] Kỹ thuật trồng tầm vông: /tin-tuc/ky-thuat-trong-cay-tam-vong/ (168 hiển thị, vị trí 25,8) + /tin-tuc/ky-thuat-trong-va-cham-soc-cay-tam-vong-tot-nhat/ (85, vị trí 19,6)
  - "Đơn vị thi công … tại tỉnh" (5 bài, phần lớn chưa index): khanh-hoa mái lá guộc, dong-nai nhà tre mái lá, op-truc Việt Nam, tre trúc TP.HCM, don-vi-thi-cong-op-tuong-tre-truc
  - "Ốp tre trúc trang trí" (16 trang Google từng thử); /du-an/op-tre-truc-trang-tri/ trùng tiêu đề với /san-pham/thi-cong-op-tre-truc-trang-tri/
  - /san-pham/mai-la-guoc/ (vật liệu) trùng tiêu đề "Mái lá guộc" với trang thi công; có 2 thẻ H1 → chỉ đổi tiêu đề trang vật liệu
- Việc treo khác: Đại ca nhắc người viết bài không đăng bài mới trùng chủ đề bài đang top; thay ảnh lấy từ web khác (vd `page20not20found20_20hunter20douglas.webp`) bằng ảnh công trình thật
- Định hướng (Đại ca chốt 01/12): không bán lẻ, chuyển đổi = thi công nhà tre, chòi tre; NHƯNG vẫn SEO mạnh bài vật liệu/kiến thức (tre luồng, cây le rừng, chống mối mọt, nứa, tầm vông) vì đây là nguồn traffic lớn nhất, rồi dẫn link nội bộ sang trang dịch vụ
- Lấy số liệu: Search Console qua Chrome của Đại ca, property **URL-prefix https://tretruc.com.vn/** (không có quyền sc-domain; dữ liệu bắt đầu 23/09/2026); GA4 property "Tretruc VN" (id 555732085, account Web100). Cách đọc bảng GSC/GA4: skill `check-seo`, file `references/chrome-gsc-ga4.md`. Báo cáo gốc: `/Users/nals_macbook_116/Desktop/smart_report/bao-cao-seo-tretruc-2026-12/`
- Sau mỗi lần sửa + push: kiểm tra site thật (Cloudflare hay giữ cache bản cũ; thử thêm `?v=<số ngẫu nhiên>` để biết bản mới đã lên) → nhờ Đại ca purge nếu cần → mới yêu cầu lập chỉ mục

## Lộ trình (mục 9 báo cáo)

Tuần 1–2:
- [ ] Tạm dừng đăng bài mới trùng chủ đề với bài đang top (việc của Đại ca / người viết bài)
- [ ] Gộp các bài tranh nhau (301), duyệt từng cặp
  - [x] "Thi công nhà chòi tre trọn gói, giá rẻ" → bài Smart content "Thi công nhà tre, chòi tre trọn gói" (Ngày 1)
  - [x] "Cách xử lý chống mối mọt cho tre từ A đến Z" → /tin-tuc/xu-ly-tre-chong-moi-mot/ (Ngày 1)
  - [x] "Tre Việt Building đơn vị thi công nhà tre trúc… 2026" + "Nhà tre là gì? Đơn vị thi công nhà tre…" → bài Smart content nhà tre, chòi tre (Ngày 1)
- [x] Khôi phục trang cây tre luồng (/san-pham/cay-tre-luong-xu-ly-chat-luong-so-1/) (Ngày 1)
- [x] 4 chuyển hướng 301 cho URL cũ đang 404, sitemap ghi đúng ngày sửa, sửa 2 sản phẩm lỗi dữ liệu cấu trúc (Ngày 1)

Tuần 2–6:
- [x] Gom cụm mành tre, rèm trúc: 41 bài → 6 trụ + trang sản phẩm (Ngày 1, đợt 3)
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

2. **Ngày 1, đợt 2 (01/12/2026): Nhóm A, gộp 5 bài chép gần y nguyên** (rà toàn site bằng so nội dung + số liệu GSC; Đại ca duyệt)
   - Cách tìm: so thân bài 143 bài/dự án/sản phẩm (TF-IDF cụm 2 chữ, bỏ khối liên hệ chung), nhóm A = giống ≥ 79% và trùng tiêu đề
   - Kiểm tra phần riêng: trang đích ĐÃ có đủ các mục của bài bị gộp (cùng nguồn, chỉ khác câu chữ) → KHÔNG sửa chữ trang đích nào; chỉ xoá bài trùng khỏi `data/` + 301 (cả 2 dạng có/không "/")
   - Đổi đường link (chữ giữ nguyên) ở 2 chỗ trỏ tới bài mái lá guột bị gộp: dự án `/du-an/thi-cong-nha-tre-mai-la/` và bài Smart content cây le rừng → trỏ thẳng `/san-pham/thi-cong-lop-mai-la-lop-guoc/`
   - Ảnh của các bài bị gộp giữ nguyên trong `html/images/` (có trang khác đang dùng ảnh trong thư mục bài mái lá guột)
   - Danh sách: tin tức 107 → 103 bài, dự án 26 → 25. Kiểm tra `_redirects`: mọi đích đều tồn tại, không có chuỗi chuyển hướng. Đã thử `wrangler dev`: 6 URL trả 301 đúng

3. **Ngày 1, đợt 3 (01/12/2026): Nhóm B, gộp 41 bài mành tre, rèm trúc, mành sáo về 7 trang trụ** (Đại ca duyệt bảng ánh xạ)
   - Trụ được bổ sung các mục hay nhất, không trùng ý, lấy nguyên chữ từ bài gộp (chi tiết từng mục ở sổ đợt 3); thêm đoạn "Xem thêm" link chéo giữa 6 trụ + trang sản phẩm
   - 41 bài xoá khỏi `data/`, 82 dòng 301 (2 dạng URL); danh sách tin tức còn 62 bài, 7 trang → 301 `/tin-tuc/page/8..12` về `/tin-tuc/` (thay rule cũ page/12 → page/11)
   - Sửa 42 link đi qua chuyển hướng: 40 khung "Bài viết mới" cố định trong bài cũ trỏ tới bài mái lá guột đã gộp ở nhóm A + 2 link nội dung → trỏ thẳng trang đích (chỉ đổi đường link)
   - Kiểm tra: 0 link hỏng, 0 link qua chuyển hướng (audit_links), `_redirects` 142 rule không đích hỏng/chuỗi; `wrangler dev`: 82/82 URL 301 đúng đích

4. **Ngày 1, đợt 4 (01/12/2026): Đồng bộ giá mành tre về 210.000–230.000 đ/m²** (Đại ca xác nhận giá đúng; bên Đại ca không kinh doanh bán lẻ, chuyển đổi là thi công nhà tre, chòi tre, giỏ hàng là tính năng có sẵn nên để nguyên. Không bán lẻ KHÔNG có nghĩa bỏ SEO bài vật liệu: tre luồng, cây le rừng… vẫn là nguồn traffic chính)
   - Sản phẩm "Mành Tre Trúc Trang Trí": giá 170.000 → 210.000 ₫ (`data/san-pham*.json`) → trang sản phẩm, /cua-hang/, danh mục, tìm kiếm, giỏ hàng, schema Offer (`"price":"210000"`) tự cập nhật khi build
   - Thẻ sản phẩm viết cố định ghi 170.000 ₫ → 210.000 ₫: 66 khung sidebar trong bài cũ (`legacy_sidebar_html`), khối sản phẩm nổi bật trang chủ (`html/index.html`), "sản phẩm liên quan" của /san-pham/thi-cong-lop-mai-la-lop-guoc/ và /san-pham/thi-cong-op-tre-truc-trang-tri/ (`legacy_related_html`)
   - Bảng giá màn sáo (trụ T5): dòng "Mành tre cao cấp" 175.000–190.000 → 210.000–230.000/m². Giữ nguyên: mành tăm tre 170–180k, mành sáo trúc 100–120k, mành sáo nứa 170–190k (sản phẩm khác); "170.000 VNĐ/m²" ở /san-pham/nha-tre/ là giá ốp tre theo đường kính, không liên quan
   - Trang chủ chỉ đổi đúng 1 dòng giá
   - Search Console 01/12: yêu cầu lập chỉ mục 6 trụ nhóm B + /san-pham/manh-tre-truc-trang-tri/ (sau khi Đại ca Purge Everything)

5. **Ngày 2 (02/12/2026): Tiêu đề trang cây nứa + sửa kỹ thuật** (Đại ca duyệt "làm luôn"; không đụng chữ/giao diện các trang đang chờ đo)
   - /tin-tuc/cay-nua/ (trang hiển thị nhiều thứ 2 site, CTR 0,5%): thêm `seo_title` "Cây nứa là cây gì? Đặc điểm, ứng dụng, cách trồng tre nứa" (cũ: "Cây Nứa - Tre Việt Building") và `seo_description` "Cây nứa là cây gì? Đặc điểm thân, lá, mo của cây tre nứa, nơi phân bố, ứng dụng trong đời sống và kỹ thuật trồng, chăm sóc, khai thác nứa rừng." (cũ: mô tả bị cắt "…lợi ích thiết thực cho con"). H1, nội dung, URL giữ nguyên. Không hứa "phân biệt nứa với tre" vì bài không có phần đó
   - /san-pham/mai-la-guoc/: H1 thứ 2 trong nội dung ("Tất tần tật về mái lá guộc…") → H2. Toàn site không còn trang nào 2 H1
   - Ảnh: build tự ghi `width`/`height` thật cho mọi `<img>` thiếu (đọc header file bằng Python thuần, CI không cần Pillow), lần đầu ghi 1.915 ảnh / 118 trang; đối chiếu 312 ảnh mẫu với PIL: đúng 100%. CSS gốc thêm `img{height:auto}` để ảnh hiển thị y như cũ. Đã kiểm trang chủ, bài thường, bài Smart content, sản phẩm, cửa hàng: không ảnh nào méo
   - Trang chủ NO_LCP: tìm ra nguyên nhân bằng cách chia nhỏ trang: slider "Tin tức" (`.news-track`) có `scroll-snap-type: x mandatory` + padding 4px → trình duyệt tự cuộn 4px lúc tải → Chrome coi là tương tác, dừng đo LCP. Sửa: `scroll-padding-inline: 4px` (vị trí snap = vị trí ban đầu, không còn cú cuộn; slider vẫn trượt như cũ). Cùng lỗi ở `.tv-gallery-track` (Smart content) → `scroll-padding-inline: 2px`. Thử ở máy: trang chủ đo được LCP (tiêu đề hero)
   - Cache CSS: `style.css` và `blocks.css` gắn `?v=20261202a` ở mọi trang (template, build.py, 13 trang tĩnh) để trình duyệt tải CSS mới ngay (CSS cache 1 ngày; nếu dùng CSS cũ thiếu `height:auto` thì ảnh có width/height sẽ méo)
   - Bài viết chậm trên di động (LCP 4,5 s): phần tử lớn nhất là ảnh đầu bài 110 KB; nén lại chỉ giảm 18% nên KHÔNG nén. HTML ~11 KB, CSS ~17 KB (gzip), font `swap`. Chờ đo PageSpeed trên site thật rồi quyết định bước tiếp

## Sổ theo dõi Ngày 1 (đọc mục này khi Đại ca bảo "check tiến độ")

### Vì sao làm
Báo cáo 12/2026: lượt nhấp từ Google giảm 33% (323 → 216, so 23/09–26/10 với 27/10–29/11), 84% phần giảm nằm ở 4 trang. Nguyên nhân khả năng cao: 19 bài mới đăng 04/10–17/11 (phần lớn qua CMS) trùng chủ đề với bài đang top → Google "đổi qua đổi lại" giữa nhiều trang (vd "thi công nhà tre": 9 trang). Cách sửa: mỗi chủ đề chỉ giữ 1 trang chính, bài trùng chép phần riêng sang rồi 301 về trang chính, để Google dồn tín hiệu (link, lịch sử, lượt nhấp) về 1 trang.

### Đã làm ngày 01/12/2026 (commit, để hoàn tác: `git revert <commit>` rồi build + push)
| # | Việc | Commit | Trang đích |
|---|---|---|---|
| 1 | Gộp "Thi công nhà chòi tre trọn gói, giá rẻ" (CMS 24/10) | 057c914 + a6f6b35 | /tin-tuc/thi-cong-nha-tre-choi-tre-tron-goi/ |
| 2 | 301 cho 4 URL cũ 404; Product → Service (Chòi Tre, Nhà Bungalow Tre); bỏ Product khi chưa có giá; sitemap lastmod theo git | b28f5c2 | |
| 3 | Gộp /san-pham/cay-tre-luong/ (CMS 20/09) + chép 3 mục nội dung, sửa 3 lỗi chữ | b0ca153 | /san-pham/cay-tre-luong-xu-ly-chat-luong-so-1/ |
| 4 | Gộp "Cách xử lý chống mối mọt cho tre từ A–Z" (CMS 24/10), bài đích CHỈ thêm 2 mục | dea29f3 | /tin-tuc/xu-ly-tre-chong-moi-mot/ |
| 5 | Gộp "Nhà tre là gì? Đơn vị thi công nhà tre…" (CMS 07/10) + "…nhà tre trúc chuyên nghiệp, trọn gói 2026" (CMS 24/10) | 6a31bcc | /tin-tuc/thi-cong-nha-tre-choi-tre-tron-goi/ |

Search Console 01/12: yêu cầu lập chỉ mục 3 trang đích; "Validate fix" lỗi Product snippets (Started 12/1/26). Đại ca đã purge cache Cloudflare 1 lần (sau việc 1–3). Còn chờ purge: `https://tretruc.com.vn/tin-tuc/don-vi-thi-cong-nha-tre-tron-goi-uy-tin-chuyen-nghiep` (bản không "/" còn trả 307 cũ).
Sitemap sau Ngày 1: 153 URL (trước 158: bớt 5 URL đã gộp).

### Mốc đo TRƯỚC khi sửa (Search Console, property https://tretruc.com.vn/)
Giai đoạn A = 23/09–26/10, B = 27/10–29/11 (34 ngày mỗi bên). Dữ liệu GSC bắt đầu 23/09/2026.

Toàn site: A 323 nhấp / 13.327 hiển thị / vị trí 7,1 → B 216 / 9.377 / 7,6. Trung bình B: 6,4 nhấp/ngày, 276 hiển thị/ngày.
Theo tuần (nhấp / hiển thị): 02/11: 55 / 2.656 · 09/11: 41 / 1.593 · 16/11: 37 / 1.432 · 23/11: 33 / 1.570.
GA4 Organic Search: A 390 phiên → B 288. Sitemap được lập chỉ mục: 106/158 (cập nhật GSC 27/11).

| Trang đích | A: nhấp / hiển thị / vị trí | B: nhấp / hiển thị / vị trí | Ghi chú mốc |
|---|---|---|---|
| /tin-tuc/thi-cong-nha-tre-choi-tre-tron-goi/ | 19 / 189 / 8,8 | 0 / 20 / 37,7 | Đăng 04/10, lên nhanh 2 tuần (tuần 05/10: 16 nhấp / 105 hiển thị) rồi tụt từ tuần 19/10. "thi công nhà tre" (3 tháng): 4 nhấp / 19 / vị trí 5,9; "nhà tre": 1 / 32 / 12,3 |
| /san-pham/cay-tre-luong-xu-ly-chat-luong-so-1/ | 22 / 1.326 / 7,5 | 0 / 84 / 18,4 | Tụt đột ngột 28/10 (trước đó 30–60 hiển thị/ngày, vị trí 6–9). Truy vấn chứa "luồng": 493 → 28 hiển thị. Vẫn được lập chỉ mục (URL Inspection 01/12) |
| /tin-tuc/xu-ly-tre-chong-moi-mot/ | 75 / 2.740 / 4,4 | 45 / 1.773 / 4,4 | Trang nhiều khách nhất. Theo tuần hiển thị: 400 (09/11), 308 (16/11), 286 (23/11). "cách xử lý tre không bị mối mọt": 4 → 0 nhấp, vị trí 1,8 → 1,6 |

Bài đã gộp (B: nhấp / hiển thị / vị trí): chòi tre giá rẻ 4 / 55 / 7 (chỉ có hiển thị từ 14/11; truy vấn "chòi tre", "tròi tre"); /san-pham/cay-tre-luong/ 0 / 95 / 7,6; chống mối mọt A–Z 2 / 80 / 10; "Nhà tre là gì? Đơn vị…" 1 / 43 (3 tháng) / 8,0; "…trọn gói 2026" 0 / 13 / 6,9.

### Kỳ vọng và rủi ro
- Lợi ích kỳ vọng (ước tính): sau 2–4 tuần, 3 trang đích lấy lại lượt hiển thị: chống mối mọt về mức ≥ 500 hiển thị/tuần như tháng 10; cây tre luồng về vị trí < 10 cho "cây luồng", "tre luồng"; bài nhà tre, chòi tre giữ vị trí ≤ 6 cho "thi công nhà tre" và có thêm "chòi tre", "nhà tre là gì". Toàn site: về ~9 nhấp/ngày sau 6 tuần (báo cáo mục 9.4)
- Rủi ro: 1–3 tuần đầu thứ hạng có thể dao động khi Google xử lý 301; truy vấn riêng của bài bị gộp (vd "chòi tre giá rẻ") có thể chưa chuyển sang trang đích ngay; danh sách /tin-tuc/ còn 11 trang (page/12 → 301 page/11); trang cây tre luồng đứng đầu "sản phẩm mới" ở sidebar do `updated_at` mới; nếu ai đó đăng lại bài trùng slug qua CMS thì đè lên chuyển hướng
- Không liên quan tới thay đổi (đừng nhầm): "nứa", "tre nứa", "tre mạnh tông" giảm lượt tìm từ tháng 11 nhưng vị trí giữ nguyên (mùa vụ)

### Kiểm tra theo mốc
Lệnh nhanh (site thật):
```
for p in /tin-tuc/thi-cong-nha-choi-tre-tron-goi-gia-re-tai-tre-viet-building/ /san-pham/cay-tre-luong/ /tin-tuc/cach-xu-ly-chong-moi-mot-cho-tre-tu-a-z-chuan-ky-thuat/ /tin-tuc/don-vi-thi-cong-nha-tre-tron-goi-uy-tin-chuyen-nghiep/ /tin-tuc/tre-viet-building-don-vi-thi-cong-nha-tre-truc-chuyen-nghiep-tron-goi-2026/ /tin-tuc/page/12/ /san-pham/cay-luong /tin-tuc/manh-tre-truc /tu-khoa/tre-tam-vong/ /du-an/op-tre-truc-trang-tri-nha-hang-heo-met-tan-binh/; do curl -s -o /dev/null -w "%{http_code} $p\n" "https://tretruc.com.vn$p"; done   # mong đợi: toàn 301
```
GSC so sánh 1 trang theo ngày: `https://search.google.com/search-console/performance/search-analytics?resource_id=https%3A%2F%2Ftretruc.com.vn%2F&num_of_months=3&breakdown=date&page=!https%3A%2F%2Ftretruc.com.vn%2F<đường dẫn mã hoá>` (cách đọc bảng: skill check-seo, references/chrome-gsc-ga4.md).

- [ ] **+1 ngày (02/12)**: lệnh nhanh ở trên toàn 301; 3 trang đích 200 và có nội dung mới; sitemap 107 URL (sau cả nhóm A, B), không còn 5 URL đã gộp; GSC Sitemaps: ngày đọc mới. Chưa xem số liệu hiệu suất (GSC trễ 1–2 ngày, quá sớm để kết luận)
- [x] **+3 ngày (04/12)**: URL Inspection 3 trang đích: "Last crawl" ≥ 01/12 (Google đã đọc bản mới). URL Inspection 1–2 URL đã gộp: Google thấy chuyển hướng. GSC theo ngày 3 trang đích (dữ liệu tới ~02/12): ghi lại, chưa kết luận. Lỗi Product snippets: tiến độ validate
- [ ] **+1 tuần (08/12)**: so 7 ngày 01–07/12 với 24–30/11 (toàn site + 3 trang đích + truy vấn "thi công nhà tre", "nhà tre", "chòi tre", "cây luồng", "tre luồng", "cách xử lý tre không bị mối mọt"). Đếm lại số trang Google thử cho "thi công nhà tre" (trước: 9). Trang Lập chỉ mục: 5 URL đã gộp chuyển sang "Page with redirect". Nếu trang đích giảm thêm > 30% so với mốc B và từ khoá chính tụt khỏi top 10 → xem URL Inspection + truy vấn của trang, cân nhắc hoàn tác đúng commit đó
- [ ] **+1 tháng (01/01/2027)**: so 31 ngày 01–31/12 với 31 ngày 31/10–30/11; đối chiếu bảng mục tiêu báo cáo mục 9.4 (6,4 → 9 nhấp/ngày; sitemap 67% → 80%); GA4 Organic Search; quyết định bước tiếp (gom cụm mành tre/rèm trúc, liên kết nội bộ, viết lại title/description trang CTR thấp)

### Kết quả theo dõi (ghi vào đây mỗi lần check)
**Mốc +3 ngày, check 04/12/2026** (GSC hiệu suất mới tới 01/12; báo cáo Lập chỉ mục cập nhật 30/11 → chưa kết luận được tăng/giảm)
- Site thật: 142/142 rule `_redirects` trả 301 đúng đích; sitemap 107 URL đều 200; nội dung mới, tiêu đề cây nứa, CSS `?v=20261202a`, giá 210000 đều đã lên. GSC đọc sitemap 04/12: Success, 107 URL
- Last crawl (URL Inspection), tất cả đang được lập chỉ mục, canonical Google chọn = chính URL: nhà tre chòi tre 04/12 01:56 · cây tre luồng 02/12 02:46 · chống mối mọt 01/12 22:45 (bản lưu có tên ảnh mới `cay-tre-co-bi-moi-mot-khong.webp` → đúng bản mới) · mái lá guộc 02/12 · tầm vông 02/12 · cây nứa 03/12 18:27 · T1 01/12, T2 01/12, T3 02/12, T4 02/12, T5 01/12, T6 01/12
- CHƯA đọc lại: /du-an/thi-cong-nha-tre/ (13/11), /du-an/thi-cong-nha-tre-mai-la/ (25/11; 2 trang này không sửa chữ) → đã yêu cầu lập chỉ mục cả 2 trang 04/12. 2 URL gộp được kiểm tra vẫn ở bản cũ: /san-pham/cay-tre-luong/ (15/11), bài chòi tre giá rẻ (14/11, vẫn báo "indexed")
- Product snippets: 0 lỗi, validate Passed, 7 mục hợp lệ
- Hiệu suất 25/11–01/12 so 18–24/11 (hầu hết TRƯỚC khi sửa, chỉ làm nền): 34 ↔ 35 nhấp; 1,6K ↔ 1,37K hiển thị; vị trí 9,1 ↔ 8,1. Ngày 01/12: 6 / 177 / 7,6. Nhà tre chòi tre 0/9/24,3 (trước 0/2/55); cây tre luồng 0/17/21,1 (trước 0/2/84); chống mối mọt 3/309/4,7 (trước 7/293/4,8); cây nứa 2/61/14,1 (trước 0/7/32,9)
- Lập chỉ mục (30/11, trước sửa): sitemap 106/158; Discovered – not indexed 45; Crawled – not indexed 7

## Sổ theo dõi Ngày 1, đợt 2 (nhóm A)

### Vì sao làm
Bài chép gần y nguyên (giống 79–98%, phần lớn trùng cả tiêu đề) khiến Google phải chọn 1 trong 2 bản, thường bỏ cả hai (nhiều bài "Discovered/Crawled – currently not indexed"). Gộp về 1 bản giúp Google dồn tín hiệu và bớt trang mỏng trong sitemap (báo cáo mục 6.2, 7.1).

### Đã làm (commit: xem `git log` dòng "nhóm A")
| Bài gộp đi (301) | Giống | Trang đích |
|---|---|---|
| /tin-tuc/quy-trinh-thi-cong-mai-la-guot/ | 98% với bài dưới, 73% với đích | /san-pham/thi-cong-lop-mai-la-lop-guoc/ |
| /tin-tuc/quy-trinh-thi-cong-mai-la-guot-dung-ky-thuat-chuan-tung-chi-tiet-tai-tre-viet-building/ | 74% với đích | /san-pham/thi-cong-lop-mai-la-lop-guoc/ |
| /tin-tuc/thi-cong-nha-tre-co-uu-diem-gi-luu-y-de-xay-dung-nha-tre-mai-la-dep-ma-ban-can-biet/ | 97% | /du-an/thi-cong-nha-tre/ |
| /tin-tuc/thi-cong-nha-tre-mai-la-giai-phap-kien-truc-xanh-tiet-kiem-va-ben-vung/ | 86% | /du-an/thi-cong-nha-tre-mai-la/ |
| /du-an/cay-tre-tam-vong/ | 79% | /san-pham/cay-tre-tam-vong-da-qua-xu-ly-so-1/ |

### Mốc đo TRƯỚC khi sửa (GSC; A = 23/09–26/10, B = 27/10–29/11; "68 ngày" = 23/09–29/11)
| Trang | 68 ngày: nhấp / hiển thị / vị trí | A → B nhấp, hiển thị | Lập chỉ mục |
|---|---|---|---|
| ĐÍCH /san-pham/thi-cong-lop-mai-la-lop-guoc/ | 23 / 1.069 / 5,0 | 16 → 7; 617 → 452 | Có |
| gộp /tin-tuc/quy-trinh-thi-cong-mai-la-guot/ | 0 / 0 | | Không có trong GSC |
| gộp /tin-tuc/quy-trinh-thi-cong-mai-la-guot-dung-ky-thuat-…/ | 0 / 0 | | Discovered – not indexed |
| ĐÍCH /du-an/thi-cong-nha-tre/ | 0 / 25 / 16,4 | 0 → 0; 0 → 25 | Có |
| gộp /tin-tuc/thi-cong-nha-tre-co-uu-diem-gi-…/ | 0 / 0 | | Discovered – not indexed |
| ĐÍCH /du-an/thi-cong-nha-tre-mai-la/ | 1 / 144 / 21,2 | 1 → 0; 108 → 36 (vị trí 15,5 → 38,4) | Có |
| gộp /tin-tuc/thi-cong-nha-tre-mai-la-giai-phap-…/ | 2 / 33 / 10,1 | 0 → 2; 0 → 33 | Có |
| ĐÍCH /san-pham/cay-tre-tam-vong-da-qua-xu-ly-so-1/ | 22 / 1.266 / 11,7 | 13 → 9; 943 → 323 | Có |
| gộp /du-an/cay-tre-tam-vong/ | 3 / 194 / 12,9 | 3 → 0; 138 → 56 | Có |

### Kỳ vọng và rủi ro
- Kỳ vọng (ước tính): sau 2–4 tuần, trang đích mái lá guộc giữ vị trí ≤ 5 và hiển thị ≥ mức A (617/34 ngày); trang tầm vông về ≥ 900 hiển thị/34 ngày; /du-an/thi-cong-nha-tre-mai-la/ lấy lại vị trí < 20. Sitemap giảm 5 URL mỏng, tỷ lệ lập chỉ mục tăng
- Rủi ro: /tin-tuc/thi-cong-nha-tre-mai-la-giai-phap-…/ đang có 2 nhấp, vị trí 10 (tốt hơn đích vị trí 21): nếu sau 2 tuần đích không lấy lại được truy vấn của bài này thì cân nhắc đảo chiều (đưa nội dung về URL tin-tuc). 1–3 tuần đầu có thể dao động
- Hoàn tác: `git revert` commit nhóm A (khôi phục data 5 bài + bỏ 10 dòng 301) rồi build + push

### Kiểm tra theo mốc (chung lịch với Ngày 1)
- [ ] +1 ngày (02/12): 10 URL (5 bài × 2 dạng) trả 301 trên site thật; sitemap không còn 5 URL
- [ ] +3 ngày (04/12; đạt 2/4, xem Kết quả theo dõi Ngày 1): URL Inspection 4 trang đích có "Last crawl" ≥ 01/12
- [ ] +1 tuần (08/12): so 01–07/12 với 24–30/11 cho 4 trang đích; trang Lập chỉ mục: 5 URL sang "Page with redirect"
- [ ] +1 tháng (01/01/2027): so 31 ngày; quyết định đảo chiều cặp nhà tre mái lá nếu cần

## Nhóm B: cụm mành tre, rèm trúc (Đại ca duyệt 01/12/2026, ĐÃ LÀM, xem "Sổ theo dõi Ngày 1, đợt 3")

47 bài cùng đăng 31/07/2025 (khoảng 46% số bài tin tức). 68 ngày GSC: 8 bài có nhấp (tổng 10 nhấp), 39 bài 0 nhấp, khoảng 28 bài chưa từng hiển thị; phần lớn "Discovered – currently not indexed". Đề xuất giữ 6 bài trụ + trang sản phẩm, mỗi trang 1 ý định tìm kiếm; bài trụ được viết lại/bổ sung các ý hay nhất của các bài gộp vào (bài trụ hiện yếu, không phải trang top nên được sửa chữ); 41 bài còn lại 301 về trụ.

| Trụ (giữ) | GSC 68 ngày nhấp / hiển thị | Bài gộp vào (301) |
|---|---|---|
| T0 Sản phẩm: /san-pham/manh-tre-truc-trang-tri/ (mua, đơn vị thi công) | 1 / 345 | co-so-thi-cong-trang-tri-manh-tre-uy-tin-tai-tp-ho-chi-minh · manh-truc-trang-tri-nghe-thuat-mua-o-dau (0/33) |
| T1 Mành tre trúc là gì, ứng dụng, trang trí: /tin-tuc/thiet-ke-tu-nhien-dep-mat-voi-manh-tre-truc/ | 1 / 159 | ung-dung-manh-tre-truc-trong-cuoc-song · khong-gian-dep-mat-tinh-te-voi-manh-tre-truc · manh-tre-truc-ve-dep-truyen-thong-trong-khong-gian-hien-dai · su-hai-hoa-giua-manh-tre-va-khong-gian (0/6) · trang-tri-manh-tre-cho-khong-gian (2/42) · su-dung-manh-tre-trang-tri-dung-cach-hop-thoi · sang-tao-khong-gian-voi-manh-truc-trang-tri · to-diem-khong-gian-cung-manh-truc-trang-tri · ung-dung-cua-manh-truc-trong-khu-nghi-duong (1/3) |
| T2 Rèm tre, rèm trúc trang trí trong nhà: /tin-tuc/rem-tre-trang-tri-nha-cua-ben-dep/ | 2 / 353 | top-nhung-mau-rem-truc-doc-dao · ton-vinh-ve-dep-thuan-viet-voi-rem-truc-trang-tri (0/4) · rem-tre-truc-thiet-ke-tu-nhien-doc-dao (1/59) · lam-moi-khong-gian-voi-rem-tre-truc · rem-tre-thu-cong-khong-lo-hu-hong (0/24) · rem-tre-truc-trang-tri-trong-nha-hang-can-chu-y-dieu-gi |
| T3 Cách chọn, bảo quản mành: /tin-tuc/tim-hieu-ve-manh-tre-va-cach-lua-chon-de-trang-tri-trong-nha/ | 1 / 238 | huong-dan-cach-chon-lua-manh-truc-chat-luong (1/64) · kinh-nghiem-chon-man-sao-tre-cuc-chuan · bao-quan-manh-tre-trang-tri-sao-cho-dung |
| T4 Mành/rèm che nắng ngoài trời, ban công, cửa sổ: /tin-tuc/lap-dat-manh-tre-che-nang-ban-cong-the-nao-cho-dung/ | 1 / 76 | tua-nang-che-mua-da-co-manh-tre-ngoai-troi · thi-cong-manh-tre-ngoai-troi · thi-cong-lap-dat-manh-truc-che-nang-gia-tot · rem-truc-che-nang · rem-truc-che-nang-chong-choi-thoi-tiet-hieu-qua · rem-truc-che-nang-ban-cong-gia-re-chat-luong · manh-truc-treo-cua-so-can-thiet-hay-khong · manh-truc-che-nang-tk-toi-gian-hien-dai · manh-tre-che-nang-va-nhung-dieu-can-biet (0/26) · loi-ich-khi-lua-chon-rem-truc-ngoai-troi-cho-khong-gian-song (0/9) · co-nen-su-dung-manh-tre-ngoai-troi-cho-ho-gia-dinh · co-manh-truc-che-nang-khong-gian-them-mat-me |
| T5 Mành sáo, màn sáo trúc: /tin-tuc/kham-pha-ve-dep-tu-nhien-cua-man-sao-truc/ | 0 / 36 | manh-sao-truc-tinh-hoa-truyen-thong-viet · manh-sao-truc-nghe-thuat-trang-tri-cho-nha-cua-sang-trong · man-sao-truc-trang-tri-sang-trong-trong-nha · man-sao-truc-nang-tam-khong-gian-song-cho-gia-dinh · loi-ich-khi-su-dung-man-sao-tre-trong-nha (0/7) · hoa-minh-vao-thien-nhien-voi-manh-sao-truc · dia-chi-cung-cap-man-sao-tre-gia-re (0/30) |
| T6 Báo giá mành tre: /tin-tuc/bao-gia-manh-tre-tai-khu-vuc-tp-hcm/ | 0 / 13 | bao-gia-manh-tre-thi-truong-hien-nay · gia-manh-tre-hien-nay-co-dat-khong (0/1) |

(Tất cả slug bài gộp nằm trong /tin-tuc/. Số trong ngoặc: nhấp / hiển thị 68 ngày; không ghi = 0 / 0.)
Cách làm khi được duyệt: mỗi trụ gom các mục hay nhất (không trùng) của bài gộp vào, thêm link qua lại giữa các trụ và về trang sản phẩm; 301 bài gộp; ghi mốc đo + checklist như các đợt trước. "rèm tre" đang tăng (15 → 171 hiển thị) nên ưu tiên T2, T4.

## Sổ theo dõi Ngày 1, đợt 3 (nhóm B: mành tre, rèm trúc)

### Vì sao làm
47 bài cùng đăng 31/07/2025 (46% số tin tức) viết đi viết lại cùng vài chủ đề; 68 ngày GSC chỉ 10 nhấp, phần lớn "Discovered – currently not indexed" → Google coi là trang mỏng/trùng, làm loãng tín hiệu và tốn lượt thu thập (báo cáo mục 6, 7.1). Gom thành 6 bài trụ dày + trang sản phẩm để mỗi ý định tìm kiếm có 1 trang mạnh.

### Đã làm
| Trụ | Đổi tiêu đề / mô tả | Mục chèn thêm (nguồn) |
|---|---|---|
| T0 /san-pham/manh-tre-truc-trang-tri/ | Không | "Cách lắp đặt mành tre chuẩn" (co-so-thi-cong-…) |
| T1 /tin-tuc/thiet-ke-tu-nhien-dep-mat-voi-manh-tre-truc/ | Có. Cũ: "THIẾT KẾ TỰ NHIÊN, ĐẸP MẮT VỚI MÀNH TRE TRÚC" → "Mành tre trúc là gì? Phân loại, cách trang trí đẹp và lưu ý khi sử dụng" | Là gì/phân loại, Nguồn gốc, Các kiểu được chọn nhiều, Lợi ích, Cách trang trí đẹp, Sử dụng đúng cách, Mành trúc trong khu nghỉ dưỡng (3.551 chữ) |
| T2 /tin-tuc/rem-tre-trang-tri-nha-cua-ben-dep/ | Không (đang lên với "rèm tre", giữ nguyên) | Nguồn gốc, Xu hướng, Thiết kế độc đáo, Lưu ý khi dùng, Lưu ý trong nhà hàng, Cách vệ sinh (2.159 chữ) |
| T3 /tin-tuc/tim-hieu-ve-manh-tre-va-cach-lua-chon-de-trang-tri-trong-nha/ | Có. Cũ: "Tìm hiểu về mành tre và cách lựa chọn để trang trí trong nhà" → "Tìm hiểu về mành tre: cách lựa chọn, quy trình sản xuất và cách bảo quản" | Quy trình sản xuất, Cách chọn mua, Kinh nghiệm chọn màn sáo, Vệ sinh/bảo quản (2.008 chữ) |
| T4 /tin-tuc/lap-dat-manh-tre-che-nang-ban-cong-the-nao-cho-dung/ | Có. Cũ: "Lắp đặt mành tre che nắng ban công thế nào cho đúng?" → "Mành tre, rèm trúc che nắng ban công, ngoài trời: ưu điểm, mẫu đẹp và cách lắp đặt" | Ưu điểm, Có nên dùng, Dùng bao lâu, Mẫu phổ biến, Ban công, Cửa sổ, Cách chọn, Lưu ý lắp ngoài trời, Giá (3.534 chữ) |
| T5 /tin-tuc/kham-pha-ve-dep-tu-nhien-cua-man-sao-truc/ | Có. Cũ: "KHÁM PHÁ VẺ ĐẸP TỰ NHIÊN CỦA MÀN SÁO TRÚC" → "Mành sáo trúc là gì? Lợi ích, cách dùng trong nhà, quán cà phê và báo giá" | Là gì, Sản xuất, Lợi ích, Dùng ở đâu, Quán cà phê, Nhà hàng, Bảo quản, Báo giá màn sáo (2.921 chữ) |
| T6 /tin-tuc/bao-gia-manh-tre-tai-khu-vuc-tp-hcm/ | Không (sửa lỗi chữ "ở cửa bạn" → "của bạn") | Cách chọn mành phù hợp nhà ở |
Mô tả (meta description) viết lại cho T1, T3, T4, T5 theo nội dung mới. KHÔNG đổi `updated_at` (để 6 bài cũ không nhảy lên đầu "tin mới" trang chủ). Ảnh bài gộp giữ nguyên chỗ cũ trong `html/images/tin-tuc/<slug>/`.

### Mốc đo TRƯỚC khi sửa
Xem bảng ánh xạ nhóm B ở trên (68 ngày 23/09–29/11: nhấp / hiển thị từng bài). Tổng cụm 47 bài: 10 nhấp, khoảng 2.300 hiển thị. Truy vấn theo dõi (A 23/09–26/10 → B 27/10–29/11, hiển thị / vị trí): "rèm tre" 15 → 171 / 9,1 → 7,2; "mành tre" 20 → 22 / 34,6 → 29,4; "mành tre trang trí" 3 → 10 / 36 → 23,1; "rem tre" 0 → 33 / 6,5; "sáo tre" 6 → 8 / 10,7 → 10. Sitemap: 153 → 107 URL sau nhóm A + B.

### Kỳ vọng và rủi ro
- Kỳ vọng (ước tính): sau 4–8 tuần, 6 trụ được lập chỉ mục hết; cụm mành/rèm từ ~2.300 lên ≥ 3.000 hiển thị/68 ngày và có ≥ 20 nhấp; "rèm tre" giữ ≤ 7, "mành tre" lên < 20. Tỷ lệ lập chỉ mục sitemap tăng mạnh (bớt khoảng 25 URL "Discovered – not indexed")
- Rủi ro: 1–3 tuần đầu hiển thị cụm có thể giảm khi Google xử lý 82 chuyển hướng; 4 trụ đổi tiêu đề có thể dao động truy vấn cũ; trang danh sách tin tức còn 7 trang (trang chủ vẫn hiện 12 tin mới nhất)
- Lưu ý chưa xử lý: (1) giá mành tre: Đại ca xác nhận 210.000–230.000 đ/m², đã đồng bộ toàn site (đợt 4); (2) một số ảnh có tên file cho thấy lấy từ website khác (vd `page20not20found20_20hunter20douglas.webp`, `bambutae28099s20mak…`) nên thay bằng ảnh công trình thật
- Hoàn tác: `git revert` commit nhóm B (khôi phục 41 bài + bỏ 82 rule + trả nội dung trụ) rồi build + push

### Kiểm tra theo mốc (chung lịch với Ngày 1)
- [ ] +1 ngày (02/12): mẫu 10 URL gộp trả 301 trên site thật (purge cache nếu còn 200); sitemap 107 URL
- [x] +3 ngày (04/12): URL Inspection 6 trụ: "Last crawl" ≥ 01/12; yêu cầu lập chỉ mục trụ nào chưa được đọc
- [ ] +1 tuần (08/12): GSC hiển thị/vị trí 6 trụ + các truy vấn ở trên; trang Lập chỉ mục: số "Discovered – not indexed" (trước: 45)
- [ ] +1 tháng (01/01/2027): so 31 ngày cụm mành/rèm; quyết định viết thêm nội dung cho trụ nào còn yếu, thay ảnh lấy từ web khác

## Sổ theo dõi Ngày 2 (cây nứa + kỹ thuật)

### Vì sao làm
- Cây nứa: trang đứng vị trí ~5 nhưng ít người bấm do tiêu đề chung chung, mô tả bị cắt; người tìm hỏi "nứa là cây gì", "cây nứa là cây gì", "tre nứa"… (báo cáo mục 5.3)
- Kỹ thuật (báo cáo mục 8.2, 8.3): ảnh thiếu kích thước gây giật trang (CLS); trang chủ PageSpeed báo NO_LCP (không chấm được điểm tốc độ); 2 thẻ H1

### Mốc đo TRƯỚC khi sửa
- /tin-tuc/cay-nua/ 68 ngày (23/09–29/11): 13 nhấp / 2.556 hiển thị / vị trí 5,2 / CTR 0,5%. A → B: nhấp 6 → 7, hiển thị 1.655 → 901, vị trí 5,1 → 5,3. Truy vấn (B, hiển thị / vị trí): "cây nứa" 136 / 10,6; "tre nứa" 104 / 4,4; "nứa" 82 / 2,9; "cây nứa là cây gì" 35 / 2,1; "nứa là gì" 35 / 6,7; hầu hết 0 nhấp. Hiển thị theo tuần dao động mạnh (10 → 930) nên so theo CTR là chính
- PageSpeed 01/12/2026: trang chủ NO_LCP (mobile + desktop, FCP mobile 2,8 s); /tin-tuc/xu-ly-tre-chong-moi-mot/ mobile 81 điểm, LCP 4,5 s, CLS 0,017; /nguyen-lieu-tre-truc/ mobile 100

### Kỳ vọng và rủi ro
- Kỳ vọng (ước tính): CTR cây nứa từ 0,5% lên ≥ 2% sau 2–4 tuần (cùng mức hiển thị ≈ +30–40 nhấp/tháng); trang chủ có điểm PageSpeed; CLS các trang giảm
- Rủi ro: đổi tiêu đề có thể làm vị trí dao động vài ngày; nếu sau 4 tuần CTR không tăng hoặc vị trí giảm > 2 bậc thì thử tiêu đề khác hoặc trả về cũ (xoá `seo_title`/`seo_description` trong data/tin-tuc/cay-nua/detail.json)
- Hoàn tác: `git revert` commit Ngày 2

### Kết quả ngay sau khi lên site (02/12/2026, PageSpeed trên site thật)
| Trang | Trước (01/12) | Sau (02/12) |
|---|---|---|
| Trang chủ, di động | NO_LCP, không chấm điểm | 99 điểm, FCP 1,1 s, LCP 1,1 s, TBT 70 ms, CLS 0,001 |
| Trang chủ, máy tính | NO_LCP | 99 điểm, LCP 0,8 s, CLS 0,002 |
| /tin-tuc/xu-ly-tre-chong-moi-mot/, di động | 81 điểm, LCP 4,5 s, CLS 0,017 | 90 điểm, FCP 0,9 s, LCP 3,6 s, CLS 0,017 |
Còn gợi ý ở bài viết: "Improve image delivery" ~225 KiB (ảnh trong bài lớn hơn khung hiển thị trên di động), render-blocking ~420 ms. Tiêu đề cây nứa mới đã lên site thật.

### Kiểm tra theo mốc
- [x] +0 (02/12): <title> cây nứa mới, CSS `?v=20261202a` trên site thật, PageSpeed như bảng trên
- [ ] +1 ngày (03/12): mở vài trang trên điện thoại xem không ảnh méo
- [ ] +1 tuần (09/12): GSC trang cây nứa 7 ngày so 7 ngày trước: CTR, vị trí, truy vấn
- [ ] +1 tháng (02/01/2027): CTR cây nứa 4 tuần; quyết định giữ / thử tiêu đề khác; PageSpeed lại 3 mẫu trang

## Khám bổ sung 04/12/2026 (chưa sửa gì trên site)
- Báo cáo: /Users/nals_macbook_116/Desktop/smart_report/bao-cao-seo-tretruc-2026-12-b/ (bảng 160 quy tắc: rules-status.tsv)
- Phát hiện: tầm vông sản phẩm sụp 04–05/11 (vt 9→46) sau 2 bài tầm vông đăng 24/10; cây nứa sụp 06–07/11 là tụt hạng (không phải CTR); core update 11/2026 chạy 10–24/11 nên không phải nguyên nhân; "thi công nhà tre" Google chọn /thi-cong-tre-truc/ (#3); GA4 0 key event; PerplexityBot bị Cloudflare chặn 403
- Đề xuất chờ duyệt: (1) đo bấm gọi/Zalo GA4, (2) gộp cụm tầm vông, (3) link từ cây le rừng sang trang thi công, (4) cho PerplexityBot; cây nứa xem lại 09/12; trang đích nhà tre + link nội bộ + nhóm C sau 15/12

## Sổ theo dõi Ngày 3 (04/12/2026): gộp cụm tầm vông + link từ cây le rừng (Đại ca duyệt 04/12)

### Vì sao làm
Khám bổ sung 04/12 (báo cáo `bao-cao-seo-tretruc-2026-12-b`, mục 4 và 8): trang sản phẩm tầm vông sụp 04–05/11 (vị trí 8,2 → 38) khoảng 10 ngày sau khi đăng 2 bài tầm vông qua CMS (24/10); 6 trang tầm vông thay nhau đứng. Cùng mẫu hình với tre luồng (đã gộp Ngày 1). Bài cây le rừng (31 nhấp/28 ngày, đứng đầu site) chưa dẫn link sang trang thi công; trang đích nhà tre chỉ có 3 link nội bộ.

### Đã làm (commit: `git log` dòng "Ngày 3"; hoàn tác: `git revert <commit>` rồi build + push)
| Bài gộp đi (301) | Trang đích | Phần chép sang đích |
|---|---|---|
| /tin-tuc/mua-tre-tam-vong-da-qua-xu-ly-o-dau-bang-gia-va-tu-van-chi-tiet/ (CMS 24/10) | /san-pham/cay-tre-tam-vong-da-qua-xu-ly-so-1/ | 2 mục H2: "Những yếu tố ảnh hưởng đến giá tre tầm vông đã qua xử lý", "Cách chọn quy cách tre tầm vông phù hợp với công trình" + 2 ảnh WebP (bảng giá đã có sẵn ở đích, trùng số) |
| /tin-tuc/cach-xu-ly-tam-vong-chuan-ky-thuat/ (CMS 24/10) | /du-an/7-buoc-xu-ly-tre-tam-vong/ | 1 mục H2 "Các phương pháp xử lý tầm vông khác" (ngâm bùn, ngâm dung dịch, sấy/hun khói, phủ keo/PU) + 2 ảnh WebP |
| /tin-tuc/ky-thuat-trong-va-cham-soc-cay-tam-vong-tot-nhat/ | /tin-tuc/ky-thuat-trong-cay-tam-vong/ | 1 đoạn "Thời điểm trồng"; sửa 2 lỗi chữ ở đích ("đào hố cho bí ngô" → "đào hố với kích thước vừa phải", "Nệm đất" → "Nén đất") |
- Không đổi title, description, H1, URL của 3 trang đích (seo_diff: CRITICAL 0)
- `_redirects`: 6 dòng 301 mới; 4 dòng cũ đang trỏ vào bài bị gộp đổi thẳng về /tin-tuc/ky-thuat-trong-cay-tam-vong/ (không qua 2 bước); tin tức còn 6 trang → 301 /tin-tuc/page/7/ về /tin-tuc/
- Cây le rừng (`content/tin-tuc/cay-le-rung.html`): thêm 1 câu cuối đoạn "chòi nghỉ bằng tre" với 2 link: /tin-tuc/thi-cong-nha-tre-choi-tre-tron-goi/ ("thi công nhà tre, chòi tre trọn gói"), /tin-tuc/bao-gia-thi-cong-nha-tre-truc-chuyen-nghiep/ ("báo giá thi công nhà tre trúc"). Không đổi tiêu đề, H1, các đoạn khác
- Đã thử bằng `wrangler dev`: 6 URL 301 đúng đích, 3 trang đích 200, ảnh mới 200; audit_links: 0 link hỏng, 0 link qua chuyển hướng
- Sidebar "bài mới" của các bài khác đổi 1 dòng (do bớt 3 bài); sitemap còn 59 bài

### Mốc đo TRƯỚC khi sửa (GSC, 08/10–04/11 → 05/11–02/12)
| Trang | Nhấp | Hiển thị | Vị trí |
|---|---|---|---|
| ĐÍCH /san-pham/cay-tre-tam-vong-da-qua-xu-ly-so-1/ | 19 → 1 | 1.069 → 54 | 8,2 → 38 |
| gộp /tin-tuc/mua-tre-tam-vong-da-qua-xu-ly-o-dau-…/ | 0 → 2 | 0 → 74 | – → 4,9 |
| ĐÍCH /du-an/7-buoc-xu-ly-tre-tam-vong/ | 0 → 0 | 9 → 63 | 4 → 6,1 |
| gộp /tin-tuc/cach-xu-ly-tam-vong-chuan-ky-thuat/ | 0 → 0 | 0 → 53 | – → 5,2 |
| ĐÍCH /tin-tuc/ky-thuat-trong-cay-tam-vong/ | 0 → 0 | 39 → 105 | 23,8 → 9,2 |
| gộp /tin-tuc/ky-thuat-trong-va-cham-soc-cay-tam-vong-tot-nhat/ | 0 → 0 | 6 → 23 | 33,8 → 42,4 |
| /tin-tuc/cay-le-rung/ (thêm link) | 35 → 31 | 832 → 664 | 3,9 → 4,5 |
| Không đụng: /tin-tuc/tre-viet-building-don-vi-cung-cap-si-le-tre-tam-vong-…/ | 4 → 5 | 123 → 108 | 7,8 → 10,1 |

### Kỳ vọng và rủi ro
- Kỳ vọng (ước tính): sau 2–4 tuần trang sản phẩm tầm vông về vị trí < 15 và ≥ 300 hiển thị/28 ngày (trước sụp: 1.069); 7 bước xử lý và kỹ thuật trồng giữ được hiển thị của bài gộp
- Rủi ro: 2 bài gộp đi đang đứng TỐT HƠN trang đích (mua tre tầm vông vị trí 4,9 so với đích 38; cách xử lý 5,2 so với 6,1). 1–3 tuần đầu có thể mất số hiển thị này. Nếu đến 01/01/2027 trang sản phẩm không lấy lại được truy vấn "mua/giá tre tầm vông" thì cân nhắc đảo chiều (khôi phục bài mua tre tầm vông, bỏ 301)
- Cây le rừng đang top: chỉ thêm 1 câu, nếu vị trí tụt > 1 bậc kéo dài 2 tuần thì gỡ câu này

### Kiểm tra theo mốc
- [x] +0 (04/12, sau push 8310f4a): site thật 301 đúng 7 URL (gồm /tin-tuc/page/7/), 3 trang đích có phần mới, cây le rừng có link mới, sitemap không còn 3 URL, ảnh mới 200. Đã yêu cầu lập chỉ mục 4 trang (sản phẩm tầm vông, 7 bước xử lý, kỹ thuật trồng tầm vông, cây le rừng): cả 4 "URL is on Google" trước khi gửi
- [ ] +1 ngày (05/12): kiểm lại 301 (cache Cloudflare)
- [ ] +3 ngày (07/12): URL Inspection 3 trang đích có "Last crawl" ≥ 05/12
- [ ] +1 tuần (11/12): so 05–11/12 với 28/11–04/12 cho 3 trang đích + cây le rừng
- [ ] +1 tháng (04/01/2027): so 28 ngày; quyết giữ hay đảo chiều theo mục rủi ro
