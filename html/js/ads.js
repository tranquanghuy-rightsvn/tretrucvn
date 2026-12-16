/* Trang đích quảng cáo /ads/ — ảnh trước/sau kéo so sánh, form đăng ký, popup pháp lý, đo GA4.
   Form gửi về CÙNG endpoint GAS với form /lien-he/ (gas/Code.js submitContact_): lưu sheet Contacts
   + báo Telegram/email. Form ads chỉ hỏi Họ tên + SĐT (như trang mẫu), nhưng GAS hiện bắt buộc email
   hợp lệ → gửi kèm email thay thế <số điện thoại>@khach-ads.tretruc.com.vn (không phải email thật của
   khách; giới hạn chống spam của GAS tính theo email nên thành ra tính theo từng số điện thoại). */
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
    track(kind, { placement: id });
  });

  // ---- Ảnh trước / sau: kéo (chuột, chạm) hoặc phím mũi tên ----
  document.querySelectorAll("[data-ba] .ba__box").forEach(function (box) {
    var handle = box.querySelector(".ba__handle");
    var dragging = false;

    function set(pct) {
      pct = Math.max(0, Math.min(100, pct));
      box.style.setProperty("--pos", pct + "%");
      if (handle) handle.setAttribute("aria-valuenow", String(Math.round(pct)));
    }
    function fromEvent(e) {
      var r = box.getBoundingClientRect();
      set(((e.clientX - r.left) / r.width) * 100);
    }

    box.addEventListener("pointerdown", function (e) {
      dragging = true;
      box.setPointerCapture(e.pointerId);
      fromEvent(e);
    });
    box.addEventListener("pointermove", function (e) {
      if (dragging) fromEvent(e);
    });
    function stop() { dragging = false; }
    box.addEventListener("pointerup", stop);
    box.addEventListener("pointercancel", stop);

    if (handle) {
      handle.addEventListener("keydown", function (e) {
        var now = parseFloat(handle.getAttribute("aria-valuenow")) || 50;
        if (e.key === "ArrowLeft") { set(now - 5); e.preventDefault(); }
        if (e.key === "ArrowRight") { set(now + 5); e.preventDefault(); }
      });
    }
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

  // ---- Form đăng ký (3 form: đầu trang, giữa trang, cuối trang) ----
  var PHONE_RE = /^(\+?84|0)[0-9 .-]{8,13}$/;

  document.querySelectorAll("[data-lead-form]").forEach(function (form) {
    var place = form.getAttribute("data-lead-form");
    var note = form.querySelector(".lead-form__note");
    var btn = form.querySelector('button[type="submit"]');
    var nameEl = form.querySelector('[name="name"]');
    var phoneEl = form.querySelector('[name="phone"]');

    function say(text, cls) {
      note.textContent = text;
      note.className = "lead-form__note" + (cls ? " " + cls : "");
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var name = nameEl.value.trim();
      var phone = phoneEl.value.trim();
      var badName = !name;
      var badPhone = !PHONE_RE.test(phone);
      nameEl.setAttribute("aria-invalid", badName ? "true" : "false");
      phoneEl.setAttribute("aria-invalid", badPhone ? "true" : "false");
      if (badName || badPhone) {
        say(badName ? "Vui lòng nhập họ và tên." : "Số điện thoại chưa đúng.", "is-error");
        (badName ? nameEl : phoneEl).focus();
        return;
      }

      var digits = phone.replace(/\D/g, "");
      var payload = {
        form: "contact",
        name: name,
        phone: phone,
        email: digits + "@khach-ads.tretruc.com.vn",
        message: "[Trang quảng cáo /ads/ - Thi công nhà tre] Form: " + place + ". Khách chỉ để lại SĐT, không có email.",
        hp: form.querySelector('[name="hp"]').value,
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
            var msg = (res && res.error) || "Gửi thất bại, vui lòng thử lại hoặc gọi 0876.915.999.";
            if (/email/i.test(msg)) msg = "Gửi thất bại, vui lòng gọi 0876.915.999.";
            say(msg, "is-error");
            return;
          }
          form.reset();
          say("Đăng ký thành công! Tre Việt Building sẽ gọi lại tư vấn sớm nhất.", "is-success");
          track("generate_lead", { form_location: place });
        })
        .then(function () { btn.disabled = false; });
    });
  });
})();
