#!/usr/bin/env python3
"""
Build HTML tĩnh cho tretruc.com.vn từ data/ (chạy bởi GitHub Actions, chỉ dùng stdlib).

Input:
  data/tin-tuc.json                  # index bài viết CMS quản lý (GAS ghi)
  data/tin-tuc/<slug>/detail.json    # content HTML từng bài
  data/legacy-tin-tuc.json           # metadata bài tĩnh có sẵn trước khi có CMS (không build lại trang)
  data/du-an.json, data/du-an/<slug>/detail.json, data/legacy-du-an.json
  data/san-pham.json, data/san-pham/<slug>/detail.json, data/legacy-san-pham.json
  templates/post.html, templates/project.html, templates/product.html
  html/images/tin-tuc|du-an|san-pham/<slug>/*   # ảnh đã được CMS đẩy thẳng vào đây
  content/tin-tuc/<slug>.html, content/du-an/<slug>.html
                                     # bài "Smart content": viết tay ở local (HTML thiết kế riêng),
                                     # KHÔNG sửa trong CMS — xem content/README.md

Output:
  html/tin-tuc/<slug>/index.html, html/tin-tuc/index.html, html/tin-tuc/page/N/index.html
  html/du-an/<slug>/index.html, html/du-an/index.html, html/du-an/page/N/index.html
  html/san-pham/<slug>/index.html
  html/cua-hang/index.html                      (vá product-grid — giữ nguyên phần còn lại)
  html/nguyen-lieu-tre-truc/index.html           (vá product-grid theo category)
  html/thi-cong-tre-truc/index.html
  html/tre-truc-trang-tri/index.html
  html/index.html                               (vá slider "Tin tức" = bài mới nhất)
  html/sitemap.xml (nếu tồn tại)
  html/js/json/search-index.json                (dữ liệu trang tìm kiếm)

Chạy local để thử: python3 scripts/build.py
"""
import html as htmllib
import json
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "html"
DATA = ROOT / "data"
CONTENT = ROOT / "content"
TEMPLATES = ROOT / "templates"
SITE = "https://tretruc.com.vn"

POSTS_PER_PAGE = 10

CATEGORIES = [
    ("nguyen-lieu-tre-truc", "Nguyên liệu tre trúc", "Nguyên Liệu Tre Trúc"),
    ("thi-cong-tre-truc", "Thi công tre trúc", "Thi Công Tre Trúc"),
    ("tre-truc-trang-tri", "Tre trúc trang trí", "Tre Trúc Trang Trí"),
]
CATEGORY_LABEL = {slug: label for slug, label, _ in CATEGORIES}
CATEGORY_LABEL_TITLE = {slug: title for slug, _, title in CATEGORIES}
CATEGORY_SLUGS = [slug for slug, _, _ in CATEGORIES]


# ---------- helpers ----------

def esc(s):
    # unescape (lặp tới khi ổn định) trước khi escape lại, tránh double-encode nếu nội dung
    # gốc lỡ chứa entity dạng chữ — unescape 1 chuỗi đã sạch là no-op, an toàn.
    s = s or ""
    for _ in range(5):
        unescaped = htmllib.unescape(s)
        if unescaped == s:
            break
        s = unescaped
    return htmllib.escape(s, quote=True)


def esc_json(s):
    # escape cho vào chuỗi JSON đặt trực tiếp trong template (không dùng json.dumps
    # vì template đã có dấu ngoặc kép bao quanh sẵn) — chỉ cần escape " và \
    s = s or ""
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ").replace("\r", "")


def load_json(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def parse_iso(s):
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return datetime(2021, 1, 1, tzinfo=timezone.utc)


def truncate(s, n=160):
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n].rsplit(" ", 1)[0] + "…"


# Dấu trang do build.py sinh ra (trang chi tiết tin tức / dự án / sản phẩm). Chỉ trang MANG DẤU
# mới bị dọn khi bản ghi không còn trong data/ (đã xoá qua CMS) — trang viết tay không bao giờ bị
# đụng. Chèn SAU <head> (đứng trước <!doctype> sẽ đẩy trình duyệt về quirks mode).
GENERATED_MARKER = "<!-- build.py:generated -->"


def mark_generated(page):
    if GENERATED_MARKER in page:
        return page
    return page.replace("<head>", "<head>\n    " + GENERATED_MARKER, 1)


def clean_orphans(section, keep_slugs, index_path):
    """Xoá html/<section>/<slug>/ mang dấu build.py mà slug không còn trong data/. Không có
    index (file thiếu/rỗng) thì KHÔNG dọn gì: thà sót trang cũ còn hơn xoá nhầm cả mục."""
    if not index_path.exists() or not keep_slugs:
        print("WARN: bỏ qua dọn trang mồ côi %s (không có dữ liệu index)" % section)
        return []
    removed = []
    for d in sorted((HTML / section).iterdir()):
        if not d.is_dir() or d.name == "page" or d.name in keep_slugs:
            continue
        page = d / "index.html"
        try:
            generated = GENERATED_MARKER in page.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            generated = False
        if generated:
            shutil.rmtree(d)
            removed.append(d.name)
    for slug in removed:
        print("dọn trang mồ côi: html/%s/%s/" % (section, slug))
    return removed


BRAND = "Tre Việt Building"
META_DESC_MAX = 160


def cap_first(s):
    s = (s or "").strip()
    return s[:1].upper() + s[1:]


def page_title(title):
    # Chỉ nối "- Tre Việt Building" khi tiêu đề chưa chứa tên thương hiệu (tránh title lặp
    # thương hiệu 2 lần như "Tre Việt Building - Đơn vị ... - Tre Việt Building").
    title = cap_first(title)
    return title if BRAND.lower() in title.lower() else "%s - %s" % (title, BRAND)


def seo_title_of(item):
    # seo_title (tuỳ chọn): <title> nguyên văn — bài chuyển từ trang cũ giữ đúng title đang có
    return (item.get("seo_title") or "").strip() or page_title(item["title"])


def seo_description_of(item):
    # seo_description (tuỳ chọn): meta description nguyên văn, không cắt/viết hoa lại
    return (item.get("seo_description") or "").strip() or meta_description(item.get("description", ""), item.get("content", ""))


def meta_description(desc, content=""):
    """Meta description từ field description của CMS (hoặc đoạn đầu content nếu trống):
    viết hoa chữ đầu, và nếu dài quá META_DESC_MAX thì cắt ở cuối câu gần nhất, không
    được thì cắt ở ranh giới từ + "…" — tránh description cụt giữa chữ / dài 300–500 ký tự."""
    s = re.sub(r"<[^>]+>", " ", desc or "")
    s = re.sub(r"\s+", " ", htmllib.unescape(s)).strip()
    if not s:
        s = re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", content or ""))).strip()
    s = cap_first(s)
    if len(s) <= META_DESC_MAX:
        return s
    head = s[:META_DESC_MAX]
    end = max(head.rfind(". "), head.rfind("! "), head.rfind("? "))
    if end >= 80:
        return head[: end + 1]
    return head.rsplit(" ", 1)[0].rstrip(",;:–-") + "…"


def fmt_price(n):
    try:
        n = int(n)
    except (TypeError, ValueError):
        return "Giá bán: Liên hệ"
    if n <= 0:
        return "Giá bán: Liên hệ"
    return "{:,}".format(n).replace(",", ".") + " ₫"


def _int(n):
    try:
        return int(n)
    except (TypeError, ValueError):
        return 0


def has_sale(prod):
    # price_old (tuỳ chọn): giá gốc, chỉ hiện khi lớn hơn giá bán
    return _int(prod.get("price_old")) > _int(prod.get("price")) > 0


def price_spans(prod):
    new = '<span class="price-new">%s</span>' % fmt_price(prod.get("price"))
    return ('<span class="price-old">%s</span>' % fmt_price(prod.get("price_old")) + new) if has_sale(prod) else new


def price_detail_html(prod):
    return price_spans(prod) if has_sale(prod) else fmt_price(prod.get("price"))


def sale_badge(prod):
    if not has_sale(prod):
        return ""
    old, new = _int(prod.get("price_old")), _int(prod.get("price"))
    return '<span class="product-badge">-%d%%</span>' % int(round((old - new) * 100.0 / old))


# Thẻ sản phẩm ở /cua-hang/, 3 trang danh mục, khối liên quan: CHƯA hiện giá gốc + nhãn giảm giá
# (giữ đúng như site đang chạy — chờ Đại ca duyệt, 30/09/2026). Muốn hiện: đổi thành True.
SHOW_SALE_ON_CARDS = False


def card_price(prod):
    return price_spans(prod) if SHOW_SALE_ON_CARDS else '<span class="price-new">%s</span>' % fmt_price(prod.get("price"))


def card_badge(prod):
    return sale_badge(prod) if SHOW_SALE_ON_CARDS else ""


def schema_description(item, desc):
    # schema_description (không có ô nhập): JSON-LD description nguyên văn của trang cũ — chỉ bài
    # chuyển từ trang HTML tĩnh mới có; CMS tự bỏ field này khi người dùng sửa mô tả
    return (item.get("schema_description") or "").strip() or desc


LEGACY_ORDER_FALLBACK = 10 ** 9


def order_sort_key(p):
    order = p.get("order")
    return order if isinstance(order, (int, float)) else LEGACY_ORDER_FALLBACK


IMG_EXTS = (".webp", ".jpg", ".jpeg", ".png")
# Ảnh chính trên trang chi tiết đã build: sản phẩm (#productMainImage) và bài viết/dự án
# (ảnh đầu tiên trong .post-detail-featured).
MAIN_IMG_RE = {
    "san-pham": re.compile(r'<img src="[^"]*/images/san-pham/[^/"]+/([^"/]+)"[^>]*id="productMainImage"'),
    "tin-tuc": re.compile(r'class="post-detail-featured">\s*<img\s+src="[^"]*/images/tin-tuc/[^/"]+/([^"/]+)"'),
    "du-an": re.compile(r'class="post-detail-featured">\s*<img\s+src="[^"]*/images/du-an/[^/"]+/([^"/]+)"'),
}


def find_image(section, slug, name, page_first=False):
    """Tên file ảnh (trong html/images/<section>/<slug>/) thực sự tồn tại cho 1 bài/sản phẩm.
    Index JSON có thể lệch với file thật (ảnh đã đổi sang .webp nhưng index vẫn ghi .jpg/.png,
    hoặc để trống) -> ảnh card/sidebar/slider/giỏ hàng bị vỡ. Thử lần lượt: đúng tên -> cùng
    tên đuôi .webp -> ảnh chính trên trang chi tiết đã build -> ảnh đầu tiên trong thư mục
    (page_first=True: ưu tiên ảnh trên trang chi tiết trước). Không có thì trả ""."""
    d = HTML / "images" / section / slug
    name = Path(name or "").name

    def from_page():
        page = HTML / section / slug / "index.html"
        if page.exists():
            m = MAIN_IMG_RE[section].search(page.read_text(encoding="utf-8"))
            if m and (d / m.group(1)).is_file():
                return m.group(1)
        return ""

    if page_first and from_page():
        return from_page()
    if name and (d / name).is_file():
        return name
    if name and (d / (Path(name).stem + ".webp")).is_file():
        return Path(name).stem + ".webp"
    found = from_page()
    if found:
        return found
    if d.is_dir():
        files = sorted(f.name for f in d.iterdir() if f.suffix.lower() in IMG_EXTS)
        if files:
            return files[0]
    return ""


def resolve_cover_file(prod):
    # sản phẩm: ưu tiên đúng ảnh cover đang hiển thị trên trang chi tiết sản phẩm
    return find_image("san-pham", prod["slug"], prod.get("cover_file"), page_first=True)


def resolve_cover(item, section):
    # bài viết/dự án: "cover" dạng "images/<section>/<slug>/<file>" (tương đối với site root)
    f = find_image(section, item["slug"], item.get("cover"))
    return "images/%s/%s/%s" % (section, item["slug"], f) if f else ""


# ---------- Smart content ----------
# content/<section>/<slug>.html = 1 bài viết/dự án viết tay ở local, toàn bộ (tiêu đề, mô tả,
# ảnh cover, nội dung) nằm trong file, CMS chỉ hiển thị và khoá không cho sửa. Đầu file là
# khối thông tin:
#   <!-- smart-content
#   title: Tiêu đề bài
#   description: Mô tả ngắn (meta description)
#   cover: cover.webp            (file trong html/images/<section>/<slug>/)
#   author: (không bắt buộc)
#   date: 2026-09-28             (ngày đăng)
#   updated: 2026-09-30          (không bắt buộc, mặc định = date)
#   -->
# Phần sau khối này là thân bài. Trùng slug với bài CMS/legacy thì Smart content thắng.

SMART_HEAD_RE = re.compile(r"^\s*<!--\s*smart-content\b(.*?)-->\s*", re.S)
SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def smart_date(s):
    s = (s or "").strip()
    return s + "T00:00:00.000Z" if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s) else s


def load_smart(section):
    items = {}
    d = CONTENT / section
    if not d.is_dir():
        return items
    for f in sorted(d.glob("*.html")):
        slug = f.stem
        where = f.relative_to(ROOT)
        if not SLUG_RE.match(slug):
            print("WARN: Smart content", where, "- tên file không phải slug hợp lệ, bỏ qua")
            continue
        text = f.read_text(encoding="utf-8")
        m = SMART_HEAD_RE.match(text)
        if not m:
            print("WARN: Smart content", where, "- thiếu khối <!-- smart-content ... --> đầu file, bỏ qua")
            continue
        meta = {}
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip()
        if not meta.get("title") or not meta.get("date"):
            print("WARN: Smart content", where, "- thiếu title hoặc date, bỏ qua")
            continue
        created = smart_date(meta["date"])
        cover = Path(meta.get("cover", "")).name
        items[slug] = {
            "id": "smart-" + slug, "slug": slug, "title": meta["title"],
            "description": meta.get("description", ""), "author": meta.get("author", ""),
            "cover": "images/%s/%s/%s" % (section, slug, cover) if cover else "",
            "created_at": created, "updated_at": smart_date(meta.get("updated")) or created,
            "content": text[m.end():].strip(), "smart": True,
        }
    return items


# CSS/JS của các khối thiết kế (tiền tố tv-) — chỉ nạp cho trang có dùng khối đó
BLOCK_ASSETS = [
    ("tv-slider", ["css/slider.css"], ["js/slider.js"]),
    ("tv-process", ["css/process.css"], ["js/blocks.js"]),
    ("tv-models|tv-faq|tv-contact|tv-h2-ico", ["css/blocks.css?v=20261202a"], []),
    ("tv-gallery|tv-video|tv-proof", ["css/blocks.css?v=20261202a"], ["js/media.js"]),
    ("tv-harms|tv-callout|tv-reasons|tv-facts|tv-panel|tv-materials|tv-wm", ["css/blocks.css?v=20261202a"], []),
    ("tv-plan", ["css/blocks.css?v=20261202a"], ["js/media.js"]),
]


def inject_block_assets(page, content, r):
    css, js = [], []
    for pattern, c, j in BLOCK_ASSETS:
        if re.search(r'class="(?:[^"]*\s)?(?:%s)[\s"]' % pattern, content or ""):
            css += [x for x in c if x not in css]
            js += [x for x in j if x not in js]
    if css:
        links = "".join('    <link rel="stylesheet" href="%s%s" />\n' % (r, x) for x in css)
        page = page.replace("  </head>", links + "  </head>", 1)
    if js:
        scripts = "".join('    <script src="%s%s"></script>\n' % (r, x) for x in js)
        page = page.replace("  </body>", scripts + "  </body>", 1)
    return page


def merge_by_slug(legacy, cms):
    by_slug = {}
    for p in legacy + cms:  # CMS ghi đè legacy nếu trùng slug
        by_slug[p["slug"]] = p
    return sorted(by_slug.values(), key=order_sort_key)


# ---------- header/footer dùng chung (độ sâu thư mục khác nhau -> tự tính tiền tố "../") ----------

def rel(depth):
    return "../" * depth


NAV_LEFT_TPL = """          <nav class="nav-menu nav-menu--left" aria-label="Menu chính bên trái">
            <a href="{r}">Trang chủ</a>
            <div class="nav-item has-dropdown">
              <a href="{r}#gioi-thieu" class="nav-dropdown-toggle">
                Giới thiệu
                <svg class="nav-caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="m6 9 6 6 6-6"></path>
                </svg>
              </a>
              <div class="nav-dropdown">
                <a href="{r}chung-toi-la-ai/">Chúng tôi là ai</a>
                <a href="{r}nang-luc-san-xuat/">Năng lực sản xuất</a>
              </div>
            </div>
            <div class="nav-item has-dropdown">
              <a href="{r}cua-hang/"{san_pham_active}>
                Sản phẩm
                <svg class="nav-caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="m6 9 6 6 6-6"></path>
                </svg>
              </a>
              <div class="nav-dropdown">
                <a href="{r}nguyen-lieu-tre-truc/"{cat_nguyen_lieu}>Nguyên liệu tre trúc</a>
                <a href="{r}thi-cong-tre-truc/"{cat_thi_cong}>Thi công tre trúc</a>
                <a href="{r}tre-truc-trang-tri/"{cat_trang_tri}>Tre trúc trang trí</a>
              </div>
            </div>
          </nav>"""

HEADER_TPL = """    <header class="site-header">
      <div class="container nav-wrapper">
        <div class="nav-col nav-col--left">
          <button class="nav-toggle" id="navToggle" aria-label="Mở menu" aria-expanded="false" aria-controls="navMenuMobile">
            <span></span>
            <span></span>
            <span></span>
          </button>

{nav_left}
        </div>

        <a href="{r}" class="brand" aria-label="Tre Việt Building - Trang chủ">
          <img src="{r}images/logo.webp" alt="Tre Việt Building">
        </a>

        <div class="nav-col nav-col--right">
          <nav class="nav-menu nav-menu--right" aria-label="Menu chính bên phải">
            <a href="{r}du-an/"{du_an_active}>Dự án</a>
            <a href="{r}tin-tuc/"{tin_tuc_active}>Tin tức</a>
            <a href="{r}lien-he/"{lien_he_active}>Liên hệ</a>
          </nav>

          <div class="nav-actions">
            <a href="{r}tim-kiem/" class="icon-btn" aria-label="Tìm kiếm">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="11" cy="11" r="7"></circle>
                <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
              </svg>
            </a>
            <button class="icon-btn" id="cartToggle" aria-label="Giỏ hàng">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="9" cy="21" r="1"></circle>
                <circle cx="20" cy="21" r="1"></circle>
                <path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"></path>
              </svg>
              <span class="cart-badge" id="cartBadge" hidden>0</span>
            </button>
          </div>
        </div>
      </div>

      <nav class="nav-menu-mobile" id="navMenuMobile" aria-label="Menu mobile">
        <a href="{r}">Trang chủ</a>
        <div class="mobile-item has-submenu">
          <button class="mobile-submenu-toggle" type="button" aria-expanded="false">
            Giới thiệu
            <svg class="nav-caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="m6 9 6 6 6-6"></path>
            </svg>
          </button>
          <div class="mobile-submenu">
            <a href="{r}chung-toi-la-ai/">Chúng tôi là ai</a>
            <a href="{r}nang-luc-san-xuat/">Năng lực sản xuất</a>
          </div>
        </div>
        <div class="mobile-item has-submenu">
          <button class="mobile-submenu-toggle" type="button" aria-expanded="false">
            Sản phẩm
            <svg class="nav-caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="m6 9 6 6 6-6"></path>
            </svg>
          </button>
          <div class="mobile-submenu">
            <a href="{r}nguyen-lieu-tre-truc/"{cat_nguyen_lieu}>Nguyên liệu tre trúc</a>
            <a href="{r}thi-cong-tre-truc/"{cat_thi_cong}>Thi công tre trúc</a>
            <a href="{r}tre-truc-trang-tri/"{cat_trang_tri}>Tre trúc trang trí</a>
          </div>
        </div>
        <a href="{r}du-an/"{du_an_active}>Dự án</a>
        <a href="{r}tin-tuc/"{tin_tuc_active}>Tin tức</a>
        <a href="{r}lien-he/"{lien_he_active}>Liên hệ</a>
      </nav>
    </header>

    <!-- Mini-cart drawer — hiện trên mọi trang -->
    <div class="cart-drawer" id="cartDrawer">
      <div class="cart-drawer-overlay" id="cartDrawerOverlay"></div>
      <div class="cart-drawer-panel">
        <div class="cart-drawer-header">
          <h3>Giỏ hàng của bạn</h3>
          <button class="cart-drawer-close" id="cartDrawerClose" aria-label="Đóng giỏ hàng">
            &times;
          </button>
        </div>
        <div class="cart-drawer-body" id="cartDrawerBody"></div>
        <div class="cart-drawer-footer">
          <div class="cart-drawer-subtotal">
            <span>Tạm tính</span>
            <strong id="cartDrawerSubtotal">0 ₫</strong>
          </div>
          <a href="{r}gio-hang/" class="btn btn-primary cart-drawer-btn">Xem giỏ hàng</a>
          <a href="{r}thanh-toan/" class="btn cart-drawer-btn cart-drawer-btn--outline">Thanh toán ngay</a>
        </div>
      </div>
    </div>
"""

FOOTER_TPL = """    <footer class="site-footer">
      <div class="container footer-grid">
        <div class="footer-col footer-col--brand">
          <img class="footer-logo" src="{r}images/logo.webp" alt="Tre Việt Building">
          <h3>Công Ty Trách Nhiệm Hữu Hạn Tre Việt Building</h3>
          <p>
            Địa chỉ: 917 Phạm Văn Đồng, Phường Linh Xuân, TP. Hồ Chí Minh.<br />
            Nhà máy sản xuất: Tổ 6, Ấp Phú Hợp, Xã Phú Lâm, Tỉnh Đồng Nai.<br />
            Website: tretruc.com.vn — Email: treviet23@gmail.com<br />
            Điện thoại / Zalo: 087.6915.999
          </p>
        </div>

        <div class="footer-col">
          <h4>Danh mục</h4>
          <ul>
            <li><a href="{r}#top">Trang chủ</a></li>
            <li><a href="{r}#gioi-thieu">Giới thiệu</a></li>
            <li><a href="{r}cua-hang/">Sản phẩm</a></li>
            <li><a href="{r}du-an/">Dự án</a></li>
            <li><a href="{r}tin-tuc/">Tin tức</a></li>
            <li><a href="{r}lien-he/">Liên hệ</a></li>
          </ul>
        </div>

        <div class="footer-col">
          <h4>Sản phẩm</h4>
          <ul>
            <li><a href="{r}nguyen-lieu-tre-truc/">Nguyên liệu tre trúc</a></li>
            <li><a href="{r}thi-cong-tre-truc/">Thi công tre trúc</a></li>
            <li><a href="{r}tre-truc-trang-tri/">Tre trúc trang trí</a></li>
          </ul>
        </div>

        <div class="footer-col">
          <h4>Kết nối</h4>
          <div class="footer-socials">
            <a href="#" aria-label="Facebook">
              <svg viewBox="0 0 24 24" fill="currentColor">
                <path d="M13.5 21v-8h2.7l.4-3.1h-3.1V8c0-.9.3-1.5 1.6-1.5h1.6V3.7C15.9 3.6 15 3.5 13.9 3.5c-2.3 0-3.9 1.4-3.9 4v2.4H7.3V13H10v8h3.5Z"></path>
              </svg>
            </a>
            <a href="#" aria-label="Instagram">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                <rect x="3" y="3" width="18" height="18" rx="5"></rect>
                <circle cx="12" cy="12" r="4"></circle>
                <circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"></circle>
              </svg>
            </a>
            <a href="#" aria-label="Twitter">
              <svg viewBox="0 0 24 24" fill="currentColor">
                <path d="M22 5.9c-.7.3-1.5.6-2.3.7.8-.5 1.5-1.3 1.8-2.3-.8.5-1.7.8-2.6 1a4.1 4.1 0 0 0-7 3.7A11.6 11.6 0 0 1 3.4 4.6a4.1 4.1 0 0 0 1.3 5.5c-.7 0-1.3-.2-1.9-.5v.1c0 2 1.4 3.6 3.3 4a4.2 4.2 0 0 1-1.9.1 4.1 4.1 0 0 0 3.8 2.9A8.2 8.2 0 0 1 2 18.4a11.6 11.6 0 0 0 6.3 1.8c7.5 0 11.7-6.3 11.7-11.7v-.5c.8-.6 1.5-1.3 2-2.1Z"></path>
              </svg>
            </a>
            <a href="#" aria-label="YouTube">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                <rect x="2" y="5" width="20" height="14" rx="4"></rect>
                <path d="M10 9.5v5l4.5-2.5Z" fill="currentColor" stroke="none"></path>
              </svg>
            </a>
          </div>
        </div>
      </div>

      <div class="footer-bottom">
        <div class="container">
          <p>© 2026 Tre Việt Building — Mang hồn quê vào cuộc sống.</p>
        </div>
      </div>
    </footer>

    <!-- Nút liên hệ nhanh nổi góc phải — Zalo + điện thoại (rung), đều gọi tới 0876.915.999 -->
    <div class="quick-contact" aria-label="Liên hệ nhanh">
      <a href="tel:+84876915999" class="quick-contact-btn quick-contact-btn--zalo" aria-label="Chat Zalo: 0876.915.999">
        <svg viewBox="0 0 48 48" aria-hidden="true">
          <path d="M11 22.5C11 15.6 17 10 24.4 10S37.8 15.6 37.8 22.5c0 6.9-6 12.5-13.4 12.5-1.6 0-3.1-.25-4.5-.72L13.6 37a.9.9 0 0 1-1.28-1L13.9 30C12.1 27.9 11 25.3 11 22.5Z" fill="#ffffff"></path>
          <text x="24" y="26.5" text-anchor="middle" font-family="Arial, sans-serif" font-size="11.5" font-weight="800" letter-spacing="-0.3" fill="#0068ff">Zalo</text>
        </svg>
      </a>
      <a href="tel:+84876915999" class="quick-contact-btn quick-contact-btn--phone quick-contact-btn--shake" aria-label="Gọi điện: 0876.915.999">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.362 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.338 1.85.573 2.81.7A2 2 0 0 1 22 16.92Z"></path>
        </svg>
      </a>
    </div>

    <script src="{r}js/cart-data.js?v=20260926"></script>
    <script src="{r}js/cart.js?v=20260926"></script>
    <script src="{r}js/script.js"></script>
"""


def header_html(depth, active=None, active_category=None):
    r = rel(depth)
    active = active or ""

    def a(name):
        return ' class="is-active"' if active == name else ""

    san_pham_active = ' class="nav-dropdown-toggle is-active"' if active == "san-pham" else ' class="nav-dropdown-toggle"'
    nav_left = NAV_LEFT_TPL.format(
        r=r,
        san_pham_active=san_pham_active,
        cat_nguyen_lieu=' class="is-active"' if active_category == "nguyen-lieu-tre-truc" else "",
        cat_thi_cong=' class="is-active"' if active_category == "thi-cong-tre-truc" else "",
        cat_trang_tri=' class="is-active"' if active_category == "tre-truc-trang-tri" else "",
    )
    return HEADER_TPL.format(
        r=r,
        nav_left=nav_left,
        du_an_active=a("du-an"),
        tin_tuc_active=a("tin-tuc"),
        lien_he_active=a("lien-he"),
        cat_nguyen_lieu=' class="is-active"' if active_category == "nguyen-lieu-tre-truc" else "",
        cat_thi_cong=' class="is-active"' if active_category == "thi-cong-tre-truc" else "",
        cat_trang_tri=' class="is-active"' if active_category == "tre-truc-trang-tri" else "",
    )


def footer_html(depth):
    return FOOTER_TPL.format(r=rel(depth))


# ---------- card renderers ----------

def post_card(p, href, r):
    # p["cover"] lưu dạng "images/<section>/<slug>/file" — tương đối với SITE ROOT, không phải
    # tương đối với trang đang render (khác "href", vốn tương đối với thư mục section). Bắt buộc
    # phải ghép thêm "r" (tiền tố độ sâu) mới đúng — thiếu bước này là bug thật đã xảy ra: ảnh
    # cover vỡ trên toàn bộ trang danh sách/phân trang dù ảnh vẫn tồn tại đúng chỗ trên site.
    cover_src = (r + p["cover"]) if p.get("cover") else (r + "images/logo.webp")
    return """                <article class="post-card">
                  <a class="post-thumb" href="%s"><img
                      src="%s"
                      alt="%s"
                      loading="lazy"
                  /></a>
                  <div class="post-body">
                    <h3>
                      <a href="%s">%s</a>
                    </h3>
                    <p>
                      %s
                    </p>
                  </div>
                </article>""" % (href, esc(cover_src), esc(p["title"]), href, esc(p["title"]), esc(truncate(p.get("description", ""), 90)))


def sidebar_post_items(posts, depth_to_section):
    items = []
    for p in posts[:5]:
        items.append('                  <li>\n                    <a href="%s%s/">%s</a>\n                  </li>' % (depth_to_section, p["slug"], esc(p["title"])))
    return "\n".join(items)


def sidebar_product_items(products, r):
    blocks = []
    for prod in products[:9]:
        href = "%ssan-pham/%s/" % (r, prod["slug"])
        blocks.append("""                <a class="sidebar-product" href="%s">
                  <img
                    src="%simages/san-pham/%s/%s"
                    alt="%s"
                    loading="lazy"
                  />
                  <div class="sidebar-product-info">
                    <h4>%s</h4>
                    <span class="price">%s</span>
                  </div>
                </a>""" % (href, r, prod["slug"], prod.get("cover_file", ""), esc(prod["title"]), esc(prod["title"]), fmt_price(prod.get("price"))))
    return "\n".join(blocks)


def product_card(prod, r):
    href = "%ssan-pham/%s/" % (r, prod["slug"])
    return """            <article class="product-card">
              <div class="product-thumb"><a href="%s"><img src="%simages/san-pham/%s/%s" alt="%s" loading="lazy"></a></div>
                <h3><a href="%s">%s</a></h3><p class="product-desc">%s</p>
                <p class="product-price">%s</p>
            </article>""" % (
        href, r, prod["slug"], prod.get("cover_file", ""), esc(prod["title"]),
        href, esc(prod["title"]), esc(truncate(prod.get("description", ""), 160)), card_price(prod),
    )


def product_grid_card(prod, r, with_categories=False):
    href = "%ssan-pham/%s/" % (r, prod["slug"])
    data_categories = ' data-categories="%s"' % esc(prod.get("category", "")) if with_categories else ""
    return """            <article class="product-card"%s>%s
              <button
                class="product-cart-btn"
                type="button"
                data-id="%s"
                aria-label="Thêm %s vào giỏ hàng"
              >
                <svg
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                >
                  <circle cx="9" cy="21" r="1"></circle>
                  <circle cx="20" cy="21" r="1"></circle>
                  <path
                    d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"
                  ></path>
                </svg>
              </button>
              <div class="product-thumb">
                <a href="%s"><img
                    src="%simages/san-pham/%s/%s"
                    alt="%s"
                    loading="lazy"
                /></a>
              </div>
              <h3>
                <a href="%s">%s</a>
              </h3>
              <p class="product-desc">
                %s
              </p>
              <p class="product-price">
                %s
              </p>
            </article>""" % (
        data_categories, card_badge(prod),
        prod["slug"], esc(prod["title"]),
        href, r, prod["slug"], prod.get("cover_file", ""), esc(prod["title"]),
        href, esc(prod["title"]),
        esc(truncate(prod.get("description", ""), 160)),
        card_price(prod),
    )


# ---------- content transform ----------

IMG_TAG_RE = re.compile(r"<img\b[^>]*>", re.S)
HEADING_RE = re.compile(r"<h[2-4]\b[^>]*>(.*?)</h[2-4]\s*>", re.S)
FIGURE_RE = re.compile(r"<figure\b[^>]*>(.*?)</figure\s*>", re.S)
FIGCAPTION_RE = re.compile(r"<figcaption\b[^>]*>(.*?)</figcaption\s*>", re.S)
ALT_RE = re.compile(r'\salt\s*=\s*"([^"]*)"', re.S)


def plain_text(fragment):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def fill_missing_alts(content, title):
    """Ảnh trong nội dung không có alt (hoặc alt rỗng) — 326 ảnh ở ~95 trang, phần lớn bài cũ:
    alt = chú thích ảnh (figcaption) nếu có, không thì tiêu đề mục (h2–h4) ngay phía trên ảnh,
    không thì tên bài. Chỉ thêm khi build, dữ liệu gốc giữ nguyên; ảnh đã có alt không đụng tới."""
    captions = {}
    for fm in FIGURE_RE.finditer(content):
        cap = FIGCAPTION_RE.search(fm.group(1))
        if cap and plain_text(cap.group(1)):
            captions[fm.start(1)] = (fm.end(1), plain_text(cap.group(1)))
    # bỏ số thứ tự đầu tiêu đề mục ("1. ", "2.3) ") — alt chỉ cần phần mô tả
    headings = [(m.start(), re.sub(r"^\d+(\.\d+)*[.)]?\s+", "", plain_text(m.group(1))))
                for m in HEADING_RE.finditer(content)]

    def alt_for(pos):
        for start, (end, cap) in captions.items():
            if start <= pos < end:
                return cap
        above = [h for at, h in headings if at < pos and len(h) >= 15]
        return above[-1] if above else title

    def repl(m):
        tag = m.group(0)
        alt = ALT_RE.search(tag)
        if alt and alt.group(1).strip():
            return tag
        text = esc(alt_for(m.start())[:125])
        if alt:
            return tag[:alt.start()] + ' alt="%s"' % text + tag[alt.end():]
        return re.sub(r"^<img\b", '<img alt="%s"' % text, tag)

    return IMG_TAG_RE.sub(repl, content)


def transform_content(content, section, slug, title=""):
    # src tương đối images/<section>/<slug>/.. giữ nguyên (đã đúng theo cấu trúc site) — chỉ thêm lazy-load
    content = re.sub(r"<img (?!loading)", '<img loading="lazy" ', content)
    content = fill_missing_alts(content, title)
    return "\n".join("                " + line if line.strip() else line for line in content.splitlines())


# ---------- builders: bài viết (tin-tuc) & dự án (du-an), dùng chung logic ----------

ASIDE_RE = re.compile(r"(<aside>)[\s\S]*?(</aside>)")


def keep_legacy_sidebar(page, item):
    """legacy_sidebar_html (không có ô nhập): cột phải NGUYÊN VĂN của trang cũ. Bài chuyển từ
    trang HTML tĩnh giữ đúng link nội bộ đang có (vd 20 trang dự án đang trỏ về trang báo giá
    ốp trần) — build không tự thay bằng "bài mới nhất" cho tới khi chủ động đổi."""
    legacy = item.get("legacy_sidebar_html")
    if not legacy:
        return page
    return ASIDE_RE.sub(lambda m: m.group(1) + legacy + m.group(2), page, count=1)


def project_info_html(rows):
    """Khối "Thông tin dự án" (tuỳ chọn): project_info = [[nhãn, giá trị], ...]."""
    rows = [(str(r[0]).strip(), str(r[1]).strip()) for r in (rows or []) if len(r) >= 2 and (str(r[0]).strip() or str(r[1]).strip())]
    if not rows:
        return ""
    items = "\n".join(
        """                  <div class="post-detail-info-row">
                    <dt>%s</dt>
                    <dd>%s</dd>
                  </div>""" % (esc(k), esc(v))
        for k, v in rows
    )
    return """              <div class="post-detail-info">
                <h3>Thông tin dự án</h3>
                <dl>
%s
                </dl>
              </div>
""" % items


def build_detail_page(item, section, tpl, all_items, products):
    slug = item["slug"]
    depth = 2
    r = rel(depth)
    cover = resolve_cover(item, section)
    cover_src = r + cover if cover else r + "images/logo.webp"
    cover_url = SITE + "/" + cover if cover else SITE + "/images/logo.webp"
    url = "%s/%s/%s/" % (SITE, section, slug)

    related = [p for p in all_items if p["slug"] != slug][:5]
    featured_products = sorted(products, key=order_sort_key)[:9]

    desc = seo_description_of(item)
    page = (
        tpl.replace("{{PAGE_TITLE}}", esc(seo_title_of(item)))
        .replace("{{TITLE}}", esc(item["title"]))
        .replace("{{TITLE_JSON}}", esc_json(item["title"]))
        .replace("{{DESCRIPTION}}", esc(desc))
        .replace("{{DESCRIPTION_JSON}}", esc_json(schema_description(item, desc)))
        .replace("{{URL}}", url)
        .replace("{{COVER_URL}}", cover_url)
        .replace("{{COVER_SRC}}", cover_src)
        .replace("{{PROJECT_INFO}}", project_info_html(item.get("project_info")))
        .replace("{{DATE_PUBLISHED}}", item.get("created_at", ""))
        .replace("{{DATE_MODIFIED}}", item.get("updated_at", item.get("created_at", "")))
        .replace("{{CONTENT}}", transform_content(item.get("content", ""), section, slug, item["title"]))
        .replace("{{SIDEBAR_POSTS}}", sidebar_post_items(related, "../"))
        .replace("{{SIDEBAR_PRODUCTS}}", sidebar_product_items(featured_products, r))
    )
    page = keep_legacy_sidebar(page, item)
    page = inject_block_assets(page, item.get("content", ""), r)
    out = HTML / section / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(mark_generated(page), encoding="utf-8")
    return out


# ---------- pagination (dùng chung cho tin-tuc và du-an) ----------

PAGE_HEADER_TITLES = {
    "tin-tuc": ("Tin tức &amp; kiến thức tre trúc",
                "Cập nhật kiến thức về các loại tre trúc, kỹ thuật xử lý, trồng trọt\n            và ứng dụng thực tế trong thi công, trang trí nội ngoại thất từ đội\n            ngũ Tre Việt Building."),
    "du-an": ("Dự án &amp; bài viết chia sẻ kinh nghiệm thi công tre trúc",
              "Tổng hợp các bài viết chia sẻ kinh nghiệm, quy trình và báo giá thi\n            công tre trúc thực tế của Tre Việt Building — từ ốp tường, ốp trần\n            đến mái lá guột và nhà tre trọn gói."),
}
SECTION_LABEL = {"tin-tuc": "Tin tức", "du-an": "Dự án"}
SECTION_DESCRIPTION = {
    "tin-tuc": "Tin tức, kiến thức về tre trúc: đặc điểm các loại tre, kỹ thuật xử lý, trồng trọt và ứng dụng trong thi công, trang trí nội ngoại thất.",
    "du-an": "Các dự án, bài viết chia sẻ kinh nghiệm thi công tre trúc của Tre Việt Building: ốp tre tầm vông, ốp trúc, mái lá guột, nhà tre và nhiều công trình khác.",
}


def pagination_nav(section, page_num, total_pages):
    if total_pages <= 1:
        return ""

    def href_for(n):
        # Cùng quy ước đường dẫn tương đối của template gốc: trang 1 nằm trong
        # <section>/, các trang sau nằm trong <section>/page/N/ — không vòng qua
        # tên section (khác cách của rel(depth), chỉ dùng cho asset/nav dùng chung).
        if page_num == 1:
            return "page/%d/" % n
        if n == 1:
            return "../../"
        return "../%d/" % n

    parts = []
    if page_num > 1:
        prev_href = href_for(page_num - 1)
        parts.append('<a href="%s" aria-label="Trang trước">‹</a>' % prev_href)

    # cửa sổ trang: luôn có 1, current-1..current+1, trang cuối; "…" nối khoảng trống
    window = {1, total_pages, page_num}
    if page_num > 1:
        window.add(page_num - 1)
    if page_num < total_pages:
        window.add(page_num + 1)
    nums = sorted(window)

    prev_n = None
    for n in nums:
        if prev_n is not None and n - prev_n > 1:
            parts.append("<span>…</span>")
        if n == page_num:
            parts.append('<span class="is-current" aria-current="page">%d</span>' % n)
        else:
            parts.append('<a href="%s">%d</a>' % (href_for(n), n))
        prev_n = n

    if page_num < total_pages:
        next_href = href_for(page_num + 1)
        parts.append('<a href="%s" aria-label="Trang sau">›</a>' % next_href)

    return '<nav class="pagination" aria-label="Phân trang">\n                ' + "\n                ".join(parts) + "\n              </nav>"


def build_listing_pages(section, merged, products):
    label = SECTION_LABEL[section]
    h1, lead = PAGE_HEADER_TITLES[section]
    description = SECTION_DESCRIPTION[section]
    total = len(merged)
    total_pages = max(1, (total + POSTS_PER_PAGE - 1) // POSTS_PER_PAGE)
    featured_products = sorted(products, key=order_sort_key)[:9]

    # dọn các thư mục page/N cũ vượt quá số trang hiện tại (tránh để lại trang rác)
    page_root = HTML / section / "page"
    if page_root.exists():
        for d in page_root.iterdir():
            if d.is_dir() and d.name.isdigit() and int(d.name) > total_pages:
                for f in d.glob("*"):
                    f.unlink()
                d.rmdir()

    for page_num in range(1, total_pages + 1):
        start = (page_num - 1) * POSTS_PER_PAGE
        page_items = merged[start:start + POSTS_PER_PAGE]
        is_page1 = page_num == 1
        depth = 1 if is_page1 else 3
        r = rel(depth)
        section_prefix = "" if is_page1 else "../../"

        title_suffix = "" if is_page1 else " - Trang %d" % page_num
        page_title = "%s%s" % (label, title_suffix)
        url = "%s/%s/" % (SITE, section) if is_page1 else "%s/%s/page/%d/" % (SITE, section, page_num)
        cover = page_items[0].get("cover") if page_items else ""
        cover_url = SITE + "/" + cover if cover else SITE + "/images/logo.webp"

        cards = "\n\n".join(post_card(p, section_prefix + p["slug"] + "/", r) for p in page_items)
        pagination = pagination_nav(section, page_num, total_pages)
        related_posts = merged[:5]
        sidebar_posts = sidebar_post_items(related_posts, section_prefix)

        breadcrumb_extra = ""
        breadcrumb_json_extra = ""
        if not is_page1:
            breadcrumb_extra = '\n            <span>/</span>\n            <span aria-current="page">Trang %d</span>' % page_num
            breadcrumb_json_extra = """,
          {
            "@type": "ListItem",
            "position": 3,
            "name": "Trang %d",
            "item": "%s"
          }""" % (page_num, url)

        page = LISTING_PAGE_TPL.format(
            title=esc(page_title),
            description=esc(description),
            url=url,
            cover_url=cover_url,
            r=r,
            section=section,
            label=label,
            h1=h1,
            lead=lead,
            cards=cards if cards else '                <p class="muted">Chưa có bài viết nào.</p>',
            pagination=pagination,
            sidebar_posts=sidebar_posts,
            sidebar_products=sidebar_product_items(featured_products, r),
            breadcrumb_extra=breadcrumb_extra,
            breadcrumb_json_extra=breadcrumb_json_extra,
            header=header_html(depth, active=section),
            footer=footer_html(depth),
        )

        if is_page1:
            out = HTML / section / "index.html"
        else:
            out = HTML / section / "page" / str(page_num) / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")

    return total_pages


LISTING_PAGE_TPL = """<!doctype html>
<html lang="vi">
  <head>
    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-VMGJXQRQ33"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());

      gtag('config', 'G-VMGJXQRQ33');
      gtag('config', 'AW-16863536201');
    </script>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="robots" content="index, follow, max-snippet:-1, max-video-preview:-1, max-image-preview:large" />
    <title>{title} | Tre Việt Building</title>
    <meta name="description" content="{description}" />
    <link rel="canonical" href="{url}" />

    <meta property="og:title" content="{title} | Tre Việt Building" />
    <meta property="og:description" content="{description}" />
    <meta property="og:image" content="{cover_url}" />
    <meta property="og:url" content="{url}" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="Tre Việt Building" />
    <meta property="og:locale" content="vi_VN" />

    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{title} | Tre Việt Building" />
    <meta name="twitter:description" content="{description}" />
    <meta name="twitter:image" content="{cover_url}" />
    <link rel="icon" href="{r}images/logo.webp" type="image/webp" />
    <link rel="stylesheet" href="{r}css/style.css?v=20261202a" />
    <link rel="stylesheet" href="{r}css/category.css" />
    <script type="application/ld+json">
      {{
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "{title}",
        "description": "{description}",
        "url": "{url}",
        "isPartOf": {{
          "@type": "WebSite",
          "creator": {{"@type": "Organization", "@id": "https://web100.vn/#organization", "name": "Web100", "url": "https://web100.vn/"}},
          "name": "Tre Việt Building",
          "url": "https://tretruc.com.vn/"
        }}
      }}
    </script>
    <script type="application/ld+json">
      {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{
            "@type": "ListItem",
            "position": 1,
            "name": "Trang chủ",
            "item": "https://tretruc.com.vn/"
          }},
          {{
            "@type": "ListItem",
            "position": 2,
            "name": "{label}",
            "item": "https://tretruc.com.vn/{section}/"
          }}{breadcrumb_json_extra}
        ]
      }}
    </script>
  </head>
  <body>
{header}
    <main>
      <section class="page-header page-header--photo">
        <div
          class="page-header-bg"
          style="background-image: url(&quot;{cover_url}&quot;);"
        ></div>
        <div class="page-header-overlay"></div>
        <div class="container">
          <nav class="breadcrumb" aria-label="Breadcrumb">
            <a href="{r}">Trang chủ</a>
            <span>/</span>
            <span aria-current="page">{label}</span>{breadcrumb_extra}
          </nav>
          <h1>{h1}</h1>
          <p class="page-lead">
            {lead}
          </p>
        </div>
      </section>

      <section class="products-section" style="padding-top: 72px">
        <div class="container">
          <div class="listing-layout">
            <div>
              <div class="listing-posts">
{cards}
              </div>

              {pagination}
            </div>

            <aside>
              <div class="sidebar-widget">
                <h3>Danh mục sản phẩm</h3>
                <div class="sidebar-cat-list">
                  <a href="{r}nguyen-lieu-tre-truc/">Nguyên liệu tre trúc</a>
                  <a href="{r}thi-cong-tre-truc/">Thi công tre trúc</a>
                  <a href="{r}tre-truc-trang-tri/">Tre trúc trang trí</a>
                </div>
              </div>

              <div class="sidebar-widget">
                <h3>Sản phẩm nổi bật</h3>
{sidebar_products}
              </div>

              <div class="sidebar-widget">
                <h3>Bài viết mới</h3>
                <ul class="sidebar-post-list">
{sidebar_posts}
                </ul>
              </div>
            </aside>
          </div>
        </div>
      </section>

      <section class="page-cta-section">
        <div class="container">
          <h2>Muốn nhận tin tức mới nhất về tre trúc?</h2>
          <p>
            Liên hệ với Tre Việt Building để được tư vấn và cập nhật thêm nhiều
            kiến thức, kinh nghiệm thi công thực tế.
          </p>
          <a href="{r}lien-he/" class="btn btn-primary">Liên hệ ngay</a>
        </div>
      </section>
    </main>

{footer}
    <!-- Google Ads: đo chuyển đổi (gửi form đăng ký, bấm gọi / Zalo) -->
    <script>
    (function () {{
      var AW        = 'AW-16863536201',
          L_FORM    = 'RqcFCImfrtkdEMnsu8NF',
          L_CONTACT = 'txeQCIyfrtkdEMnsu8NF',
          daBan     = {{}};

      function ban(nhan, khoa) {{
        if (typeof gtag !== 'function') return;
        if (khoa) {{ if (daBan[khoa]) return; daBan[khoa] = true; }}
        gtag('event', 'conversion', {{ send_to: AW + '/' + nhan }});
      }}

      document.addEventListener('click', function (e) {{
        var a = (e.target && e.target.closest) ? e.target.closest('a') : null;
        if (!a) return;
        var href = (a.getAttribute('href') || '').toLowerCase();
        if (href.indexOf('tel:') === 0 ||
            href.indexOf('zalo.me') !== -1 ||
            href.indexOf('zalo://') === 0) {{
          ban(L_CONTACT, 'contact');
        }}
      }}, true);

      document.addEventListener('submit', function (e) {{
        var f = e.target;
        if (!f || f.tagName !== 'FORM') return;
        if (!f.className || f.className.indexOf('lead-form') === -1) return;

        var hp = f.querySelector('[name="hp"]');
        if (hp && hp.value) return;

        var phone = f.querySelector('[name="phone"]');
        if (!phone || phone.value.replace(/\\D/g, '').length < 9) return;

        ban(L_FORM, 'form');
      }}, true);
    }})();
    </script>
  </body>
</html>
"""


# ---------- sản phẩm (san-pham) ----------

def offers_jsonld(url, price):
    """Offer trong JSON-LD Product — chỉ khi có giá thật. Giá 0 = "Giá bán: Liên hệ" trên trang;
    khai báo "price": "0" thì Google có thể hiện sản phẩm là miễn phí / 0 ₫ trên kết quả tìm kiếm."""
    if not price:
        return ""
    return (',"offers":{"@type":"Offer","url":"%s","priceCurrency":"VND","price":"%d",'
            '"availability":"https://schema.org/InStock","itemCondition":"https://schema.org/NewCondition"}' % (url, int(price)))


SERVICE_CATEGORY = "thi-cong-tre-truc"
SERVICE_AREAS = ["Thành phố Hồ Chí Minh", "Lâm Đồng", "Đồng Nai", "Khánh Hòa"]


def product_jsonld(prod, category, url, price, title_json, desc_json, cover_url, sku):
    """JSON-LD của trang sản phẩm (01/12/2026, báo cáo SEO 12/2026 mục 8.2):
    - Có giá: Product + Offer (giữ nguyên như trước).
    - Chưa có giá ("Giá bán: Liên hệ") + danh mục thi công: Service — Product không có
      offers/review/aggregateRating bị Search Console báo lỗi (Chòi Tre, Nhà Bungalow Tre).
    - Chưa có giá + vật liệu: không khai báo Product (không đủ điều kiện, chỉ sinh lỗi)."""
    if price:
        return ('  <script type="application/ld+json">{"@context":"https://schema.org","@type":"Product","name":"%s",'
                '"image":["%s"],"description":"%s","sku":"%s","brand":{"@type":"Brand","name":"Tre Việt Building"}%s}</script>\n'
                % (title_json, cover_url, desc_json, sku, offers_jsonld(url, price)))
    if category == SERVICE_CATEGORY:
        return ('  <script type="application/ld+json">{"@context":"https://schema.org","@type":"Service","name":"%s",'
                '"serviceType":"%s","image":["%s"],"description":"%s","url":"%s",'
                '"provider":{"@type":["Organization","HomeAndConstructionBusiness"],"@id":"%s/#org","name":"Tre Việt Building","url":"%s/"},'
                '"areaServed":[%s]}</script>\n'
                % (title_json, title_json, cover_url, desc_json, url, SITE, SITE,
                   ",".join('{"@type":"AdministrativeArea","name":"%s"}' % a for a in SERVICE_AREAS)))
    return ""


def build_product_detail(prod, all_products):
    slug = prod["slug"]
    category = prod.get("category") or CATEGORY_SLUGS[0]
    depth = 2
    r = rel(depth)
    images = prod.get("images") or ([prod["cover_file"]] if prod.get("cover_file") else [])
    cover_file = images[0] if images else ""
    cover_src = "%simages/san-pham/%s/%s" % (r, slug, cover_file) if cover_file else r + "images/logo.webp"
    cover_url = "%s/images/san-pham/%s/%s" % (SITE, slug, cover_file) if cover_file else SITE + "/images/logo.webp"
    url = "%s/san-pham/%s/" % (SITE, slug)

    thumbs = "\n".join(
        '            <img src="%simages/san-pham/%s/%s" alt="%s - ảnh %d" class="%s" data-full="%simages/san-pham/%s/%s" loading="lazy">'
        % (r, slug, img, esc(prod["title"]), i + 1, "is-active" if i == 0 else "", r, slug, img)
        for i, img in enumerate(images)
    )

    related = [p for p in all_products if p["slug"] != slug][:3]
    related_html = "\n".join(product_card(p, rel(depth)) for p in related)

    price = prod.get("price") or 0
    tpl = (TEMPLATES / "product.html").read_text(encoding="utf-8")
    content = (prod.get("content", "") or "").strip()
    if not content:
        # không có mô tả: bỏ cả khối tab "Mô tả sản phẩm" (giống trang sản phẩm cũ)
        tpl = re.sub(r"\{\{TABS_START\}\}[\s\S]*?\{\{TABS_END\}\}", "", tpl)
    tpl = tpl.replace("{{TABS_START}}", "").replace("{{TABS_END}}", "")
    stock = (prod.get("stock_text") or "").strip()
    stock_html = '              <p class="product-detail-stock in-stock">%s</p>\n' % esc(stock) if stock else ""
    if len(images) <= 1:
        # 1 ảnh: không có dải thumbnail (giống trang sản phẩm cũ)
        tpl = tpl.replace('\n          <div class="product-detail-gallery-thumbs">\n{{GALLERY_THUMBS}}\n          </div>', "")
    desc = seo_description_of(prod)
    tpl = tpl.replace("{{PRODUCT_JSONLD}}", product_jsonld(
        prod, category, url, price, esc_json(prod["title"]),
        esc_json(schema_description(prod, desc)), cover_url, esc(str(prod.get("sku") or slug))))
    page = (
        tpl.replace("{{PAGE_TITLE}}", esc(seo_title_of(prod)))
        .replace("{{TITLE}}", esc(prod["title"]))
        .replace("{{TITLE_JSON}}", esc_json(prod["title"]))
        .replace("{{DESCRIPTION}}", esc(desc))
        .replace("{{DESCRIPTION_JSON}}", esc_json(schema_description(prod, desc)))
        .replace("{{URL}}", url)
        .replace("{{COVER_URL}}", cover_url)
        .replace("{{SKU}}", esc(str(prod.get("sku") or slug)))
        .replace("{{SLUG}}", slug)
        .replace("{{STOCK}}", stock_html)
        .replace("{{CATEGORY_LABEL}}", esc(CATEGORY_LABEL_TITLE.get(category, "")))
        .replace("{{CATEGORY_LABEL_JSON}}", esc_json(CATEGORY_LABEL_TITLE.get(category, "")))
        .replace("{{CATEGORY_SLUG}}", category)
        .replace("{{CATEGORY_URL}}", "%s/%s/" % (SITE, category))
        .replace("{{NAV_ACTIVE_NGUYEN_LIEU}}", ' class="is-active"' if category == "nguyen-lieu-tre-truc" else "")
        .replace("{{NAV_ACTIVE_THI_CONG}}", ' class="is-active"' if category == "thi-cong-tre-truc" else "")
        .replace("{{NAV_ACTIVE_TRANG_TRI}}", ' class="is-active"' if category == "tre-truc-trang-tri" else "")
        .replace("{{GALLERY_MAIN_SRC}}", cover_src)
        .replace("{{GALLERY_THUMBS}}", thumbs)
        .replace("{{PRICE_DISPLAY}}", price_detail_html(prod))
        .replace("{{CONTENT}}", fill_missing_alts(content, prod["title"]))
        .replace("{{RELATED_PRODUCTS}}", prod.get("legacy_related_html") or related_html)
    )
    out = HTML / "san-pham" / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(mark_generated(page), encoding="utf-8")
    return out


# Khớp theo thụt lề: dòng mở "<indent><div class="product-grid"...>" và dòng đóng
# "<indent></div>" cùng mức thụt lề — không phụ thuộc những gì theo sau (khác nhau giữa
# trang category — đóng ngay trước </section> — và /cua-hang/ — còn 1 đoạn <p> rỗng phía sau).
PRODUCT_GRID_RE = re.compile(
    r'^(?P<indent>[ \t]*)(?P<open><div class="product-grid"[^>]*>)\n.*?\n(?P=indent)</div>\n',
    re.S | re.M,
)


def patch_product_grid(path, products, with_categories=False):
    """Vá lại <div class="product-grid"> ... </div> trong 1 trang danh mục/cửa hàng đã có sẵn,
    giữ nguyên mọi phần khác của trang (FAQ, benefits, hero...) — không build lại toàn trang."""
    if not path.exists():
        print("WARN: không tìm thấy", path, "- bỏ qua vá product-grid")
        return
    s = path.read_text(encoding="utf-8")
    r = "../"
    cards = "\n".join(product_grid_card(p, r, with_categories=with_categories) for p in products)

    def repl(m):
        return "%s%s\n%s\n%s</div>\n" % (m.group("indent"), m.group("open"), cards, m.group("indent"))

    new_s, n = PRODUCT_GRID_RE.subn(repl, s, count=1)
    if not n:
        print("WARN: không tìm thấy product-grid trong", path, "- bỏ qua")
        return
    new_s = patch_item_list_jsonld(new_s, products)
    path.write_text(new_s, encoding="utf-8")
    print("vá product-grid:", path.relative_to(ROOT), "(%d sản phẩm)" % len(products))


ITEM_LIST_RE = re.compile(
    r'(?P<indent>[ \t]*)<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "ItemList",.*?</script>',
    re.S,
)


def patch_item_list_jsonld(s, products):
    """JSON-LD ItemList của trang cửa hàng/danh mục — trước đây viết tay nên lệch với lưới sản
    phẩm (thiếu sản phẩm mới). Sinh lại cùng thứ tự với lưới; trang không có khối này thì giữ nguyên."""
    i = "      "
    items = ",\n".join(
        '%s    {\n%s      "@type": "ListItem",\n%s      "position": %d,\n%s      "url": "%s/san-pham/%s/"\n%s    }'
        % (i, i, i, n + 1, i, SITE, p["slug"], i)
        for n, p in enumerate(products)
    )
    block = (
        '    <script type="application/ld+json">\n%s{\n%s  "@context": "https://schema.org",\n%s  "@type": "ItemList",\n'
        '%s  "itemListElement": [\n%s\n%s  ]\n%s}\n    </script>' % (i, i, i, i, items, i, i)
    )
    return ITEM_LIST_RE.sub(lambda m: block, s, count=1)


HOME_NEWS_COUNT = 12
NEWS_TRACK_RE = re.compile(
    r'^(?P<indent>[ \t]*)(?P<open><div class="news-track" id="newsTrack">)\n.*?\n(?P=indent)</div>\n',
    re.S | re.M,
)


def home_news_slide(p):
    href = "tin-tuc/%s/" % p["slug"]
    cover_src = p["cover"] if p.get("cover") else "images/logo.webp"
    return """              <article class="news-slide">
                <a class="news-thumb" href="%s"
                  ><img
                    src="%s"
                    alt="%s"
                    loading="lazy"
                /></a>
                <h3><a href="%s">%s</a></h3>
                <p class="news-excerpt">
                  %s
                </p>
                <a href="%s" class="news-link">Đọc tiếp →</a>
              </article>""" % (
        href, esc(cover_src), esc(p["title"]), href, esc(p["title"]),
        esc(cap_first(truncate(p.get("description", ""), 90))), href,
    )


def patch_home_news(posts_latest):
    """Vá slider "Tin tức" trên trang chủ bằng HOME_NEWS_COUNT bài mới nhất — trước đây
    danh sách này viết tay cố định nên bài mới đăng qua CMS không hiện ở trang chủ. Dot của
    slider do js/script.js tự sinh theo số slide, không cần sửa gì thêm."""
    path = HTML / "index.html"
    if not path.exists():
        print("WARN: không tìm thấy", path, "- bỏ qua vá tin tức trang chủ")
        return
    s = path.read_text(encoding="utf-8")
    slides = "\n".join(home_news_slide(p) for p in posts_latest[:HOME_NEWS_COUNT])

    def repl(m):
        return "%s%s\n%s\n%s</div>\n" % (m.group("indent"), m.group("open"), slides, m.group("indent"))

    new_s, n = NEWS_TRACK_RE.subn(repl, s, count=1)
    if not n:
        print("WARN: không tìm thấy newsTrack trong html/index.html - bỏ qua")
        return
    path.write_text(new_s, encoding="utf-8")
    print("vá tin tức trang chủ: html/index.html (%d bài)" % min(len(posts_latest), HOME_NEWS_COUNT))


# ---------- sitemap ----------

# lastmod theo lần cuối NỘI DUNG trang đổi (01/12/2026, báo cáo SEO 12/2026 mục 8.2): trước đây
# bài lấy updated_at trong data (sửa bằng script không cập nhật trường này) và trang tĩnh giữ
# ngày viết tay 2026-09-06, nên Google không biết trang đã sửa. Nay lấy ngày commit git cuối
# cùng của FILE NGUỒN (data/<mục>/<slug>/detail.json, content/<mục>/<slug>.html, hoặc
# html/<trang>/index.html với trang tĩnh); file đang có thay đổi chưa commit = hôm nay.
# CI checkout với fetch-depth: 0 nên có đủ lịch sử. Không có git: giữ cách cũ.
LASTMOD_IGNORE_COMMITS = {
    "5c6647501b5d54c6ec81f2378a41841d0b4a0374",  # 31/12: gắn thẻ Google Ads toàn site, nội dung trang không đổi
    "5b2eb18a2694e42a92a4fb148d179fc59bf07922",  # 30/09: chuyển 120 trang cũ vào data/, nội dung trang không đổi
}
_GIT_DATE_CACHE = {}


def _today_vn():
    from datetime import timedelta
    return (datetime.now(timezone.utc) + timedelta(hours=7)).strftime("%Y-%m-%d")


def git_lastmod(path):
    """Ngày (YYYY-MM-DD) nội dung file đổi lần cuối theo git, None nếu không xác định được."""
    path = Path(path)
    if path in _GIT_DATE_CACHE:
        return _GIT_DATE_CACHE[path]
    val = None
    if path.exists():
        try:
            rel_path = str(path.relative_to(ROOT))
            st = subprocess.run(["git", "status", "--porcelain", "--", rel_path], cwd=ROOT,
                                capture_output=True, text=True, timeout=30)
            if st.returncode == 0:
                if st.stdout.strip():
                    val = _today_vn()
                else:
                    lg = subprocess.run(["git", "log", "-n", "20", "--format=%H %cs", "--", rel_path], cwd=ROOT,
                                        capture_output=True, text=True, timeout=30)
                    for line in lg.stdout.splitlines():
                        h, d = line.split()
                        if h not in LASTMOD_IGNORE_COMMITS:
                            val = d
                            break
        except (OSError, ValueError, subprocess.SubprocessError):
            val = None
    _GIT_DATE_CACHE[path] = val
    return val


def item_lastmod(section, p):
    base = parse_iso(p.get("updated_at")).strftime("%Y-%m-%d")
    src = (ROOT / "content" / section / ("%s.html" % p["slug"])) if p.get("smart") \
        else (ROOT / "data" / section / p["slug"] / "detail.json")
    g = git_lastmod(src)
    return max(base, g) if g else base


def build_sitemap(posts, projects, products):
    path = HTML / "sitemap.xml"
    if not path.exists():
        print("WARN: không tìm thấy html/sitemap.xml — bỏ qua")
        return
    s = path.read_text(encoding="utf-8")
    blocks = re.findall(r"[ \t]*<url>.*?</url>\n?", s, flags=re.S)
    kept = [
        b for b in blocks
        if not re.search(r"<loc>%s/(tin-tuc|du-an|san-pham)/[^<]+/</loc>" % re.escape(SITE), b)
    ]

    def refresh_static(b):
        m = re.search(r"<loc>%s/([^<]*)</loc>" % re.escape(SITE), b)
        if not m:
            return b
        g = git_lastmod(HTML / m.group(1) / "index.html")
        return re.sub(r"<lastmod>[^<]*</lastmod>", "<lastmod>%s</lastmod>" % g, b) if g else b
    kept = [refresh_static(b) for b in kept]

    def url_block(loc, lastmod):
        return "    <url>\n        <loc>%s</loc>\n        <lastmod>%s</lastmod>\n        <priority>0.6</priority>\n    </url>\n" % (loc, lastmod)

    new_blocks = []
    for p in posts:
        new_blocks.append(url_block("%s/tin-tuc/%s/" % (SITE, p["slug"]), item_lastmod("tin-tuc", p)))
    for p in projects:
        new_blocks.append(url_block("%s/du-an/%s/" % (SITE, p["slug"]), item_lastmod("du-an", p)))
    for p in products:
        new_blocks.append(url_block("%s/san-pham/%s/" % (SITE, p["slug"]), item_lastmod("san-pham", p)))

    out = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    out += "".join(kept) + "".join(new_blocks) + "</urlset>\n"
    path.write_text(out, encoding="utf-8")
    print("built html/sitemap.xml (%d bài, %d dự án, %d sản phẩm)" % (len(posts), len(projects), len(products)))


def build_search_index(posts_latest, projects_latest, products):
    """Sinh lại js/json/search-index.json (dữ liệu cho /tim-kiem/) từ toàn bộ bài/dự án/sản
    phẩm — trước đây file này viết tay nên thiếu bài mới đăng qua CMS và giữ tên ảnh cũ
    (.jpg/.png đã đổi sang .webp) -> ảnh kết quả tìm kiếm bị vỡ. Đường dẫn tuyệt đối "/"."""
    def entry(title, desc, url, image, category, price=None):
        return {
            "title": title,
            "excerpt": cap_first(truncate(desc, 160)),
            "url": url,
            "image": "/" + image if image else "/images/logo.webp",
            "category": category,
            "price": price,
        }

    items = [entry(p["title"], p.get("description", ""), "/tin-tuc/%s/" % p["slug"], p.get("cover"), "Tin tức")
             for p in posts_latest]
    items += [entry(p["title"], p.get("description", ""), "/du-an/%s/" % p["slug"], p.get("cover"), "Dự án")
              for p in projects_latest]
    for p in products:
        cover = "images/san-pham/%s/%s" % (p["slug"], p["cover_file"]) if p.get("cover_file") else ""
        price = fmt_price(p.get("price")) if (p.get("price") or 0) > 0 else None
        items.append(entry(p["title"], p.get("description", ""), "/san-pham/%s/" % p["slug"], cover, "Sản phẩm", price))
    path = HTML / "js" / "json" / "search-index.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("built html/js/json/search-index.json (%d mục)" % len(items))


# ---------- llms.txt (chuẩn llmstxt.org: tóm tắt site cho AI/LLM đọc) ----------
# Thông tin doanh nghiệp lấy từ trang chủ, /chung-toi-la-ai/, /nang-luc-san-xuat/, /lien-he/ và
# schema Organization. Đổi thông tin công ty thì sửa ở đây (đồng bộ với các trang trên).
LLMS_COMPANY = [
    ("Tên thương hiệu", "Tre Việt Building"),
    ("Tên pháp nhân", "Công ty TNHH Tre Việt Building"),
    ("Mã số thuế", "0317901412"),
    ("Năm thành lập", "2016"),
    ("Trụ sở chính", "917 Phạm Văn Đồng, Phường Linh Xuân, Thành phố Hồ Chí Minh"),
    ("Nhà máy sản xuất", "Tổ 6, Ấp Phú Hợp, Xã Phú Lâm, Tỉnh Đồng Nai (HTX tầm vông Tố Lan)"),
    ("Vùng nguyên liệu", "Hơn 200 ha tre trúc tại Huyện Đạ Tẻh, Tỉnh Lâm Đồng, do công ty chủ động canh tác và thu mua"),
    ("Quy mô", "Hơn 40 nhân sự, nhà xưởng 1.200 m², hơn 150 dự án đã thực hiện, đội ngũ hơn 15 năm kinh nghiệm thi công tre"),
    ("Khu vực phục vụ", "Toàn quốc; trọng tâm TP. Hồ Chí Minh, Đồng Nai, Lâm Đồng, Khánh Hòa"),
    ("Điện thoại / Zalo", "087.6915.999 (+84 876 915 999)"),
    ("Email", "treviet23@gmail.com"),
    ("Website", "https://tretruc.com.vn/"),
    ("Facebook", "https://www.facebook.com/tretructhienphuc.hcm/"),
]
LLMS_PAGES = [
    ("Trang chủ", "", "Giới thiệu tổng quan, sản phẩm nổi bật, dự án và tin tức mới"),
    ("Chúng tôi là ai", "chung-toi-la-ai/", "Giới thiệu công ty, lĩnh vực kinh doanh, cam kết"),
    ("Năng lực sản xuất", "nang-luc-san-xuat/", "Nhà xưởng, máy móc, quy trình gia công, vùng nguyên liệu"),
    ("Liên hệ", "lien-he/", "Địa chỉ trụ sở, nhà máy, điện thoại, email, form yêu cầu tư vấn"),
    ("Cửa hàng", "cua-hang/", "Toàn bộ sản phẩm và dịch vụ kèm giá tham khảo"),
    ("Nguyên liệu tre trúc", "nguyen-lieu-tre-truc/", "Tre tầm vông, tre luồng, trúc, mái lá guộc đã xử lý chống mối mọt"),
    ("Thi công tre trúc", "thi-cong-tre-truc/", "Thiết kế thi công trọn gói nhà tre, bungalow, chòi tre, ốp tre, lợp mái lá"),
    ("Tre trúc trang trí", "tre-truc-trang-tri/", "Mành tre trúc, ốp tường, ốp trần trang trí"),
    ("Dự án", "du-an/", "Công trình thực tế và kinh nghiệm thi công"),
    ("Tin tức", "tin-tuc/", "Kiến thức về các loại tre, xử lý chống mối mọt, kỹ thuật thi công, báo giá"),
]


def build_llms_txt(posts_latest, projects_latest, products):
    """Sinh html/llms.txt: thông tin công ty + danh sách đầy đủ trang/sản phẩm/dự án/bài viết
    (tự cập nhật mỗi lần build, kể cả bài đăng qua CMS và Smart content)."""
    def clean(s, n=200):
        return truncate(htmllib.unescape(htmllib.unescape(s or "")), n)

    def item(title, url, desc=""):
        title = re.sub(r"\s*[-–|]\s*Tre Việt Building\s*$", "", cap_first(clean(title, 200)), flags=re.I)
        desc = cap_first(clean(desc))
        if desc.lower().rstrip(". ") == title.lower():
            desc = ""
        return "- [%s](%s%s)" % (title, SITE, url) + (": " + desc if desc else "")

    L = ["# Tre Việt Building (tretruc.com.vn)", ""]
    L.append("> Tre Việt Building (Công ty TNHH Tre Việt Building) là đơn vị thiết kế, thi công trọn gói công trình "
             "tre trúc và cung cấp nguyên liệu tre trúc đã xử lý chống mối mọt tại Việt Nam: nhà tre, chòi tre, "
             "bungalow, quán cafe, nhà hàng, resort, ốp trần tường tre trúc, lợp mái lá guộc; cung cấp tre tầm vông, "
             "tre luồng, cây trúc, mành tre trúc. Trụ sở tại TP. Hồ Chí Minh, nhà máy tại Đồng Nai, vùng nguyên liệu "
             "hơn 200 ha tại Lâm Đồng.")
    L.append("")
    L.append("Website viết bằng tiếng Việt. Giá trên website là giá tham khảo, có thể thay đổi theo quy cách, "
             "số lượng và địa điểm thi công; báo giá chính xác cần liên hệ trực tiếp qua hotline/Zalo 087.6915.999.")
    L += ["", "## Thông tin doanh nghiệp", ""]
    L += ["- %s: %s" % (k, v) for k, v in LLMS_COMPANY]
    L += ["", "## Dịch vụ chính", ""]
    L += [
        "- Thiết kế, thi công trọn gói nhà tre, chòi tre, bungalow tre, quán cafe, nhà hàng, homestay, resort bằng tre (kết cấu tre tầm vông, tre luồng, tre uốn cong)",
        "- Thi công ốp trần, ốp tường, vách ngăn tre trúc trang trí",
        "- Thi công lợp mái lá guộc (mái lá guột) chống nóng",
        "- Cung cấp nguyên liệu tre trúc đã xử lý chống mối mọt (ngâm thuốc, luộc boron, hun khói, phơi khô): tre tầm vông, tre luồng, cây trúc, cây le",
        "- Sản xuất mành tre trúc, nội thất tre (bàn ghế, đèn, tủ) cho nhà hàng, quán cafe, khách sạn",
    ]
    L += ["", "## Trang chính", ""]
    L += [item(n, "/" + u, d) for n, u, d in LLMS_PAGES]
    for slug, label, _ in CATEGORIES:
        in_cat = [p for p in products if p.get("category") == slug]
        if not in_cat:
            continue
        L += ["", "## Sản phẩm: %s" % label, ""]
        for p in in_cat:
            price = (p.get("price") or 0)
            note = "Giá tham khảo: %s" % fmt_price(price) if price > 0 else "Giá: liên hệ"
            desc = cap_first(clean(p.get("description", ""), 160))
            if desc.lower().rstrip(". ") == clean(p["title"]).lower():
                desc = ""
            L.append(item(p["title"], "/san-pham/%s/" % p["slug"], (desc + " " if desc else "") + "(" + note + ")"))
    smart = [("tin-tuc", p) for p in posts_latest if p.get("smart")] + [("du-an", p) for p in projects_latest if p.get("smart")]
    if smart:
        L += ["", "## Bài viết chuyên sâu (ảnh và thông tin thực tế từ xưởng, công trình)", ""]
        L += [item(p["title"], "/%s/%s/" % (s, p["slug"]), p.get("description", "")) for s, p in smart]
    L += ["", "## Dự án", ""]
    L += [item(p["title"], "/du-an/%s/" % p["slug"], p.get("description", "")) for p in projects_latest]
    L += ["", "## Tin tức và kiến thức", ""]
    L += [item(p["title"], "/tin-tuc/%s/" % p["slug"], p.get("description", "")) for p in posts_latest]
    L += ["", "## Optional", ""]
    L += [
        "- [Sitemap XML](%s/sitemap.xml): Danh sách đầy đủ URL kèm ngày cập nhật" % SITE,
        "- [Tìm kiếm](%s/tim-kiem/): Tìm sản phẩm, dự án, bài viết theo từ khóa (tham số ?q=)" % SITE,
    ]
    path = HTML / "llms.txt"
    path.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("built html/llms.txt (%d sản phẩm, %d dự án, %d bài)" % (len(products), len(projects_latest), len(posts_latest)))


def build_cart_data_js(products):
    """Sinh lại js/cart-data.js (catalog cho giỏ hàng) từ toàn bộ sản phẩm (CMS + legacy).
    cart.js đọc window.PRODUCT_CATALOG từ file này — không sửa tay, mất khi build lại."""
    path = HTML / "js" / "cart-data.js"
    lines = ["window.PRODUCT_CATALOG = {"]
    for p in products:
        price = p.get("price") or 0
        image = "images/san-pham/%s/%s" % (p["slug"], p.get("cover_file", ""))
        price_field = '"priceLabel": "Liên hệ", ' if price <= 0 else ""
        lines.append(
            '  "%s": { "name": %s, "price": %d, %s"image": %s },'
            % (p["slug"], json.dumps(p["title"], ensure_ascii=False), int(price), price_field, json.dumps(image, ensure_ascii=False))
        )
    lines.append("};")
    text = (
        "// Catalog sản phẩm dùng cho giỏ hàng — TỰ SINH bởi scripts/build.py từ dữ liệu CMS,\n"
        "// không sửa tay (sẽ mất khi build lại).\n" + "\n".join(lines) + "\n"
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print("built html/js/cart-data.js (%d sản phẩm)" % len(products))


# ---------- main ----------

# ---------- kích thước ảnh (width/height) ----------
# 01/12/2026 (báo cáo SEO 12/2026 mục 8.2): 2.744/2.878 ảnh thiếu width/height -> trang "giật" khi
# tải (CLS). Cuối mỗi lần build, ghi kích thước THẬT của file ảnh vào <img> nào chưa có cả width lẫn
# height. CSS gốc có `img{height:auto}` nên ảnh hiển thị y như cũ, chỉ giữ chỗ đúng tỉ lệ khi tải.
# Đọc header file bằng Python thuần (CI không có Pillow). Ảnh ngoài site / không đọc được: bỏ qua.
import struct
_IMG_DIM_CACHE = {}


def image_size(path):
    if path in _IMG_DIM_CACHE:
        return _IMG_DIM_CACHE[path]
    dim = None
    try:
        with open(path, "rb") as f:
            head = f.read(64)
            if head[:8] == b"\x89PNG\r\n\x1a\n":
                dim = struct.unpack(">II", head[16:24])
            elif head[:6] in (b"GIF87a", b"GIF89a"):
                dim = struct.unpack("<HH", head[6:10])
            elif head[:4] == b"RIFF" and head[8:12] == b"WEBP":
                kind = head[12:16]
                if kind == b"VP8 ":
                    w, h = struct.unpack("<HH", head[26:30]); dim = (w & 0x3FFF, h & 0x3FFF)
                elif kind == b"VP8L":
                    b0, b1, b2, b3 = head[21:25]
                    dim = (1 + (((b1 & 0x3F) << 8) | b0), 1 + (((b3 & 0xF) << 10) | (b2 << 2) | ((b1 & 0xC0) >> 6)))
                elif kind == b"VP8X":
                    dim = (1 + int.from_bytes(head[24:27], "little"), 1 + int.from_bytes(head[27:30], "little"))
            elif head[:2] == b"\xff\xd8":
                f.seek(2)
                while True:
                    marker = f.read(2)
                    if len(marker) < 2 or marker[0] != 0xFF:
                        break
                    while marker[1] == 0xFF:
                        marker = marker[:1] + f.read(1)
                    m = marker[1]
                    if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7:
                        continue
                    seg = f.read(2)
                    if len(seg) < 2:
                        break
                    ln = struct.unpack(">H", seg)[0]
                    if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                        data = f.read(5)
                        h, w = struct.unpack(">HH", data[1:5]); dim = (w, h)
                        break
                    f.seek(ln - 2, 1)
    except OSError:
        dim = None
    if dim and (dim[0] <= 0 or dim[1] <= 0):
        dim = None
    _IMG_DIM_CACHE[path] = dim
    return dim


_IMG_TAG_RE = re.compile(r"<img\b[^>]*>", re.S)


def add_missing_img_dims():
    """Ghi width/height cho <img> thiếu cả hai, trên mọi html/**/index.html (idempotent)."""
    changed_files = added = 0
    for page in HTML.rglob("index.html"):
        if "/admin/" in str(page).replace("\\", "/"):
            continue
        text = page.read_text(encoding="utf-8")

        def fix(m):
            nonlocal added
            tag = m.group(0)
            if re.search(r"\swidth\s*=", tag) or re.search(r"\sheight\s*=", tag):
                return tag
            sm = re.search(r'\ssrc\s*=\s*"([^"]+)"', tag)
            if not sm:
                return tag
            src = htmllib.unescape(sm.group(1)).split("?")[0].split("#")[0]
            if src.startswith(("http:", "https:", "data:", "//")) or not src.strip():
                return tag
            from urllib.parse import unquote
            src = unquote(src)
            path = (HTML / src.lstrip("/")) if src.startswith("/") else (page.parent / src)
            try:
                path = path.resolve()
            except OSError:
                return tag
            dim = image_size(path) if path.is_file() else None
            if not dim:
                return tag
            added += 1
            return re.sub(r"\s*/?>$", lambda e: ' width="%d" height="%d"%s' % (dim[0], dim[1], e.group(0)), tag, count=1)

        new = _IMG_TAG_RE.sub(fix, text)
        if new != text:
            page.write_text(new, encoding="utf-8")
            changed_files += 1
    print("ảnh: ghi width/height cho %d ảnh trong %d trang" % (added, changed_files))


def main():
    cms_posts = load_json(DATA / "tin-tuc.json", [])
    legacy_posts = load_json(DATA / "legacy-tin-tuc.json", [])
    smart_posts = load_smart("tin-tuc")
    posts = merge_by_slug(legacy_posts, cms_posts + list(smart_posts.values()))

    cms_projects = load_json(DATA / "du-an.json", [])
    legacy_projects = load_json(DATA / "legacy-du-an.json", [])
    smart_projects = load_smart("du-an")
    projects = merge_by_slug(legacy_projects, cms_projects + list(smart_projects.values()))

    cms_products = load_json(DATA / "san-pham.json", [])
    legacy_products = load_json(DATA / "legacy-san-pham.json", [])
    products = merge_by_slug(legacy_products, cms_products)
    for p in products:
        p["cover_file"] = resolve_cover_file(p)
    for section, items in (("tin-tuc", posts), ("du-an", projects)):
        for p in items:
            p["cover"] = resolve_cover(p, section)
            # description trống -> card/slider không có mô tả; lấy tạm đoạn đầu nội dung bài
            if not (p.get("description") or "").strip():
                detail = p if p.get("smart") else load_json(DATA / section / p["slug"] / "detail.json", {})
                p["description"] = meta_description("", detail.get("content", ""))

    # sắp mới nhất trước cho card/sidebar (order chỉ dùng để CMS admin sắp thủ công nếu cần)
    posts_latest = sorted(posts, key=lambda p: p.get("updated_at", ""), reverse=True)
    projects_latest = sorted(projects, key=lambda p: p.get("updated_at", ""), reverse=True)

    post_tpl = (TEMPLATES / "post.html").read_text(encoding="utf-8")
    project_tpl = (TEMPLATES / "project.html").read_text(encoding="utf-8")

    built_posts = 0
    for p in smart_posts.values():
        build_detail_page(p, "tin-tuc", post_tpl, posts_latest, products)
        built_posts += 1
    for p in cms_posts:
        if p["slug"] in smart_posts:
            continue  # Smart content cùng slug đã build ở trên
        dj = DATA / "tin-tuc" / p["slug"] / "detail.json"
        if not dj.exists():
            print("WARN: thiếu", dj.relative_to(ROOT), "- bỏ qua")
            continue
        build_detail_page(load_json(dj, {}), "tin-tuc", post_tpl, posts_latest, products)
        built_posts += 1

    built_projects = 0
    for p in smart_projects.values():
        build_detail_page(p, "du-an", project_tpl, projects_latest, products)
        built_projects += 1
    for p in cms_projects:
        if p["slug"] in smart_projects:
            continue
        dj = DATA / "du-an" / p["slug"] / "detail.json"
        if not dj.exists():
            print("WARN: thiếu", dj.relative_to(ROOT), "- bỏ qua")
            continue
        build_detail_page(load_json(dj, {}), "du-an", project_tpl, projects_latest, products)
        built_projects += 1

    built_products = 0
    for p in cms_products:
        dj = DATA / "san-pham" / p["slug"] / "detail.json"
        if not dj.exists():
            print("WARN: thiếu", dj.relative_to(ROOT), "- bỏ qua")
            continue
        build_product_detail(load_json(dj, {}), products)
        built_products += 1

    # dọn trang chi tiết của bản ghi đã xoá qua CMS (chỉ trang mang dấu build.py)
    clean_orphans("tin-tuc", {p["slug"] for p in posts}, DATA / "tin-tuc.json")
    clean_orphans("du-an", {p["slug"] for p in projects}, DATA / "du-an.json")
    clean_orphans("san-pham", {p["slug"] for p in products}, DATA / "san-pham.json")

    tin_tuc_pages = build_listing_pages("tin-tuc", posts_latest, products)
    du_an_pages = build_listing_pages("du-an", projects_latest, products)

    # cửa hàng: toàn bộ sản phẩm; mỗi trang category: chỉ sản phẩm của category đó
    products_latest = sorted(products, key=lambda p: p.get("updated_at", ""), reverse=True)
    patch_product_grid(HTML / "cua-hang" / "index.html", products_latest, with_categories=True)
    for slug in CATEGORY_SLUGS:
        in_cat = [p for p in products_latest if p.get("category") == slug]
        patch_product_grid(HTML / slug / "index.html", in_cat)

    patch_home_news(posts_latest)
    build_sitemap(posts, projects, products)
    build_cart_data_js(products_latest)
    build_search_index(posts_latest, projects_latest, products)
    build_llms_txt(posts_latest, projects_latest, sorted(products, key=order_sort_key))
    add_missing_img_dims()

    print(
        "Done: %d bai (%d trang) + %d du an (%d trang) + %d san pham | tong %d bai, %d du an, %d san pham | smart content: %d bai, %d du an"
        % (built_posts, tin_tuc_pages, built_projects, du_an_pages, built_products, len(posts), len(projects), len(products),
           len(smart_posts), len(smart_projects))
    )


if __name__ == "__main__":
    main()
