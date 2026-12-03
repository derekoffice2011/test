(function () {
  var data = window.JG_STORES || [];
  var lang = document.documentElement.lang === "en" ? "en" : "zh";
  var search = document.getElementById("store-search");
  var regionBtns = document.querySelectorAll("[data-region]");
  var facBtns = document.querySelectorAll("[data-fac]");
  var list = document.getElementById("store-results");
  var count = document.getElementById("result-count");
  if (!list) return;

  var state = { q: "", region: "all", fac: [] };

  regionBtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      state.region = btn.getAttribute("data-region");
      regionBtns.forEach(function (b) {
        b.classList.toggle("is-on", b === btn);
        b.setAttribute("aria-pressed", b === btn ? "true" : "false");
      });
      render();
    });
  });

  facBtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var fac = btn.getAttribute("data-fac");
      if (state.fac.indexOf(fac) >= 0) {
        state.fac = state.fac.filter(function (x) { return x !== fac; });
      } else {
        state.fac.push(fac);
      }
      btn.classList.toggle("is-on");
      btn.setAttribute("aria-pressed", btn.classList.contains("is-on") ? "true" : "false");
      render();
    });
  });

  if (search) {
    search.addEventListener("input", function () {
      state.q = search.value.trim().toLowerCase();
      render();
    });
  }

  function text(store, field) {
    var v = store[field];
    if (v && typeof v === "object") return v[lang] || v.zh || "";
    return v || "";
  }

  function hoursHtml(store) {
    var rows = (store.hours && store.hours[lang]) || (store.hours && store.hours.zh) || [];
    if (!rows.length) {
      var raw = store.hours_raw && (store.hours_raw[lang] || store.hours_raw.zh);
      return raw ? "<div>" + escapeHtml(raw) + "</div>" : "";
    }
    return rows.map(function (h) {
      return "<div><span>" + escapeHtml(h.days) + "</span><span>" + escapeHtml(h.open) + "–" + escapeHtml(h.close) + "</span></div>";
    }).join("");
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c];
    });
  }

  function matches(store) {
    if (state.region !== "all" && store.region !== state.region) return false;
    if (state.fac.length) {
      for (var i = 0; i < state.fac.length; i++) {
        if ((store.facilities || []).indexOf(state.fac[i]) < 0) return false;
      }
    }
    if (state.q) {
      var hay = [
        text(store, "name"),
        text(store, "address"),
        store.phone_display || store.phone || "",
        store.slug || ""
      ].join(" ").toLowerCase();
      if (hay.indexOf(state.q) < 0) return false;
    }
    return true;
  }

  function storeHref(slug) {
    var root = document.body.getAttribute("data-root") || "";
    return root + "store/" + slug + "/";
  }

  var labels = lang === "en" ? {
    address: "Address", hours: "Opening hours", phone: "Tel",
    maze: "Maze", party: "Party", view: "Store page",
    count: function (n, t) { return n + " of " + t + " stores"; },
    empty: "No stores match this search."
  } : {
    address: "地址", hours: "營業時間", phone: "電話",
    maze: "彈跳迷宮", party: "派對", view: "分店頁",
    count: function (n, t) { return "顯示 " + n + " / " + t + " 間分店"; },
    empty: "沒有符合條件的分店。"
  };

  function render() {
    var filtered = data.filter(matches);
    if (count) count.textContent = labels.count(filtered.length, data.length);
    if (!filtered.length) {
      list.innerHTML = '<p class="empty">' + labels.empty + "</p>";
      return;
    }
    list.innerHTML = filtered.map(function (s) {
      var fac = (s.facilities || []).map(function (f) {
        return '<span class="fac">' + escapeHtml(labels[f] || f) + "</span>";
      }).join("");
      var tel = s.phone_tel || s.phone;
      var display = s.phone_display || s.phone;
      return (
        '<article class="store-card">' +
          '<div>' +
            '<h2><a href="' + storeHref(s.slug) + '">' + escapeHtml(text(s, "name")) + "</a></h2>" +
            '<dl class="nap">' +
              "<dt>" + labels.address + "</dt><dd>" + escapeHtml(text(s, "address")) + "</dd>" +
              "<dt>" + labels.phone + '</dt><dd><a class="tel" href="tel:' + escapeHtml(tel) + '">' + escapeHtml(display) + "</a></dd>" +
            "</dl>" +
            (fac ? '<div class="fac-pills">' + fac + "</div>" : "") +
          "</div>" +
          '<div><div class="hours" aria-label="' + labels.hours + '">' + hoursHtml(s) + "</div></div>" +
          '<p style="margin:0"><a class="btn btn-primary" href="' + storeHref(s.slug) + '">' + labels.view + "</a></p>" +
        "</article>"
      );
    }).join("");
  }

  render();
})();
