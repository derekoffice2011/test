(function () {
  const nav = document.getElementById("site-nav");
  const toggle = document.querySelector(".nav-toggle");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      const open = !nav.classList.contains("open");
      nav.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.setAttribute("aria-label", open ? "關閉選單" : "開啟選單");
    });
  }

  const listEl = document.getElementById("store-list");
  if (!listEl) return;

  const regionLabels = { hki: "港島", kln: "九龍", nt: "新界" };
  const params = new URLSearchParams(location.search);
  let region = params.get("region") || "all";
  let facilities = new Set();
  if (params.get("facility")) {
    params.get("facility").split(",").forEach(function (f) {
      if (f) facilities.add(f);
    });
  }
  let query = params.get("q") || "";

  const search = document.getElementById("store-q");
  if (search && query) search.value = query;

  document.querySelectorAll("[data-region]").forEach(function (btn) {
    btn.setAttribute("aria-pressed", btn.getAttribute("data-region") === region ? "true" : "false");
    btn.addEventListener("click", function () {
      region = btn.getAttribute("data-region");
      document.querySelectorAll("[data-region]").forEach(function (b) {
        b.setAttribute("aria-pressed", b === btn ? "true" : "false");
      });
      render();
    });
  });
  document.querySelectorAll("[data-facility]").forEach(function (btn) {
    const key = btn.getAttribute("data-facility");
    btn.setAttribute("aria-pressed", facilities.has(key) ? "true" : "false");
    btn.addEventListener("click", function () {
      if (facilities.has(key)) facilities.delete(key);
      else facilities.add(key);
      btn.setAttribute("aria-pressed", facilities.has(key) ? "true" : "false");
      render();
    });
  });
  if (search) {
    search.addEventListener("input", function () {
      query = search.value.trim();
      render();
    });
  }

  function weekdayInHK() {
    const day = new Date().toLocaleString("en-US", { timeZone: "Asia/Hong_Kong", weekday: "short" });
    return { Sun: "日", Mon: "一", Tue: "二", Wed: "三", Thu: "四", Fri: "五", Sat: "六" }[day];
  }

  function matchesDay(label, today) {
    const s = label.replace(/\s/g, "");
    if (s.includes("公眾假期") && !s.includes("至") && !s.includes("、") && s !== "公眾假期") {
      /* fall through */
    }
    if (s === "公眾假期") return false;
    if (s.includes("一至日")) return true;
    const map = { 一: 1, 二: 2, 三: 3, 四: 4, 五: 5, 六: 6, 日: 7 };
    const t = map[today];
    const range = s.match(/([一二三四五六日])至([一二三四五六日])/);
    if (range) {
      const a = map[range[1]], b = map[range[2]];
      if (a && b && t >= a && t <= b) return true;
    }
    if (s.includes(today)) return true;
    return false;
  }

  function todayHours(hours) {
    const today = weekdayInHK();
    const preferred = hours.filter(function (h) {
      return matchesDay(h.days, today) && h.days !== "公眾假期";
    });
    // Prefer a specific day over a broad range if both match
    preferred.sort(function (a, b) {
      return a.days.length - b.days.length;
    });
    return preferred[0] || null;
  }

  function mapsUrl(store) {
    return "https://www.google.com/maps/search/?api=1&query=" +
      encodeURIComponent("美國冒險樂園 " + store.name + " " + store.address);
  }

  function render() {
    const q = query.toLowerCase();
    const shown = window.JG_STORES.filter(function (s) {
      if (region !== "all" && s.region !== region) return false;
      if (facilities.size) {
        for (const f of facilities) {
          if (!s.facilities.includes(f)) return false;
        }
      }
      if (q) {
        const hay = (s.name + " " + s.address + " " + (regionLabels[s.region] || "")).toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    const count = document.getElementById("store-count");
    count.textContent = "顯示 " + shown.length + " 間分店（共 " + window.JG_STORES.length + " 間）";

    if (!shown.length) {
      listEl.innerHTML = '<p class="empty">搵唔到符合條件嘅分店，試下改搜尋字或篩選。</p>';
      return;
    }

    listEl.innerHTML = shown.map(function (s) {
      const th = todayHours(s.hours || []);
      const hoursLine = th
        ? '<p class="hours"><strong>今日 ' + th.open + "–" + th.close + "</strong>（" + th.days + "）</p>"
        : "";
      const allHours = (s.hours || []).map(function (h) {
        return h.days + " " + h.open + "–" + h.close;
      }).join("；");
      const badges = [
        s.facilities.includes("maze") ? '<span class="badge">彈跳迷宮</span>' : "",
        s.facilities.includes("party") ? '<span class="badge party">派對</span>' : ""
      ].join("");
      return (
        '<article class="store" id="' + encodeURIComponent(s.name) + '">' +
          "<h2>" + s.name + "</h2>" +
          '<p class="meta">' + (regionLabels[s.region] || "") + " · " + s.address + "</p>" +
          hoursLine +
          (allHours ? '<p class="hours">營業時間：' + allHours + "</p>" : "") +
          (badges ? '<div class="badges">' + badges + "</div>" : "") +
          '<div class="store-actions">' +
            (s.phone ? '<a href="tel:' + s.phone_tel + '">致電 ' + s.phone + "</a>" : "") +
            '<a href="' + mapsUrl(s) + '" target="_blank" rel="noopener noreferrer">地圖</a>' +
          "</div>" +
        "</article>"
      );
    }).join("");
  }

  fetch("data/stores.json")
    .then(function (r) { return r.json(); })
    .then(function (data) {
      window.JG_STORES = data;
      render();
    })
    .catch(function () {
      listEl.innerHTML = '<p class="empty">分店資料暫時載入唔到。</p>';
    });
})();
