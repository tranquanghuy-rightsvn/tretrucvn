/* Trang đích quảng cáo /ads/ — form báo giá, popup pháp lý, đo chuyển đổi GA4.
   Form gửi về CÙNG endpoint GAS với form /lien-he/ (xem js/cart.js, gas/Code.js submitContact_):
   lưu vào sheet Contacts + báo Telegram/email. GAS hiện bắt buộc name + email + phone hợp lệ. */
(function () {
  "use strict";

  var ENDPOINT =
    "https://script.google.com/macros/s/AKfycbzhZkx5lKE0l0jknzs38RwP1NWnEBofUyNRb4xKAmV1AB0S5mWQGjWWQyXQg2-LWYSZ/exec";

  function track(name, params) {
    if (typeof window.gtag === "function") window.gtag("event", name, params || {});
  }

  // ---- Đo lượt bấm gọi / Zalo / CTA ----
  document.addEventListener("click", function (e) {
    var el = e.target.closest("[data-track]");
    if (!el) return;
    var id = el.getAttribute("data-track");
    var kind = id.indexOf("call") === 0 ? "click_call" : id.indexOf("zalo") === 0 ? "click_zalo" : "click_cta";
    track(kind, { placement: id, page_location: location.pathname });
  });

  // ---- Popup pháp lý (thẻ <dialog>) ----
  document.querySelectorAll("[data-open]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var dlg = document.getElementById(btn.getAttribute("data-open"));
      if (dlg && typeof dlg.showModal === "function") dlg.showModal();
    });
  });
  document.querySelectorAll("dialog.modal").forEach(function (dlg) {
    dlg.addEventListener("click", function (e) {
      if (e.target === dlg || e.target.hasAttribute("data-close")) dlg.close();
    });
  });

  // ---- Form báo giá ----
  var PHONE_RE = /^[0-9+ .-]{8,20}$/;
  var EMAIL_RE = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

  function val(form, name) {
    var el = form.querySelector('[name="' + name + '"]');
    return el ? el.value.trim() : "";
  }

  function mark(form, name, bad) {
    var el = form.querySelector('[name="' + name + '"]');
    if (el) el.setAttribute("aria-invalid", bad ? "true" : "false");
    return bad ? el : null;
  }

  document.querySelectorAll("[data-lead-form]").forEach(function (form) {
    var note = form.querySelector(".lead-form__note");
    var btn = form.querySelector('button[type="submit"]');

    function say(text, cls) {
      note.textContent = text;
      note.className = "lead-form__note" + (cls ? " " + cls : "");
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var name = val(form, "name");
      var phone = val(form, "phone");
      var email = val(form, "email");

      var firstBad =
        mark(form, "name", !name) ||
        mark(form, "phone", !PHONE_RE.test(phone)) ||
        mark(form, "email", !EMAIL_RE.test(email));
      // gọi đủ 3 lần để đánh dấu mọi ô sai, không dừng ở ô đầu tiên
      mark(form, "phone", !PHONE_RE.test(phone));
      mark(form, "email", !EMAIL_RE.test(email));
      if (firstBad) {
        say(!name ? "Vui lòng nhập họ tên." : !PHONE_RE.test(phone) ? "Số điện thoại không hợp lệ." : "Email không hợp lệ.", "is-error");
        firstBad.focus();
        return;
      }

      var parts = ["[Trang quảng cáo /ads/ - Thi công nhà tre]", "Hạng mục: " + (val(form, "type") || "-")];
      if (val(form, "area")) parts.push("Diện tích: " + val(form, "area") + " m²");
      if (val(form, "place")) parts.push("Khu vực: " + val(form, "place"));
      if (val(form, "note")) parts.push("Ghi chú: " + val(form, "note"));

      var payload = {
        form: "contact",
        name: name,
        email: email,
        phone: phone,
        message: parts.join("\n"),
        hp: val(form, "hp"),
      };

      btn.disabled = true;
      say("Đang gửi...");

      fetch(ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: JSON.stringify(payload),
      })
        .then(function (res) { return res.json(); })
        .catch(function () { return { ok: false, error: "Không kết nối được máy chủ. Vui lòng gọi 0876.915.999." }; })
        .then(function (res) {
          if (!res || !res.ok) {
            say((res && res.error) || "Gửi thất bại, vui lòng thử lại hoặc gọi 0876.915.999.", "is-error");
            return;
          }
          form.reset();
          say("Cảm ơn bạn! Tre Việt Building sẽ gọi lại tư vấn sớm nhất.", "is-success");
          track("generate_lead", { form_location: form.closest(".side") ? "sidebar" : "article", item_category: payload.message.split("\n")[1] });
        })
        .then(function () { btn.disabled = false; });
    });
  });
})();
