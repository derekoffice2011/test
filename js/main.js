(function () {
  var nav = document.getElementById("site-nav");
  var toggle = document.querySelector(".nav-toggle");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = !nav.classList.contains("open");
      nav.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.setAttribute("aria-label", open ? "關閉選單" : "開啟選單");
      if (document.documentElement.lang === "en") {
        toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      }
    });
  }

  var listEl = document.getElementById("store-list");
  if (!listEl) return;

  var lang = listEl.getAttribute("data-lang") || "zh";
  var prefix = listEl.getAttribute("data-prefix") || "../store/";
  var labels = lang === "en"
    ? { hki: "Hong Kong Island", kln: "Kowloon", nt: "New Territories", maze: "JPG Maze", party: "Party", today: "Today", hours: "Opening hours", call: "Call", map: "Map", detail: "Details", shown: "Showing", of: "of", empty: "No branches match. Try another word or filter.", fail: "The branch list could not be loaded." }
    : { hki: "港島", kln: "九龍", nt: "新界", maze: "彈跳迷宮", party: "派對", today: "今日", hours: "營業時間", call: "致電", map: "地圖", detail: "分店詳情", shown: "顯示", of: "共", empty: "搵唔到符合條件嘅分店，試下改搜尋字或篩選。", fail: "分店資料暫時載入唔到。" };

  var params = new URLSearchParams(location.search);
  var region = params.get("region") || "all";
  var facilities = new Set();
  if (params.get("facility")) {
    params.get("facility").split(",").forEach(function (f) { if (f) facilities.add(f); });
  }
  var query = params.get("q") || "";
  var search = document.getElementById("store-q");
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
    var key = btn.getAttribute("data-facility");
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
    var day = new Date().toLocaleString("en-US", { timeZone: "Asia/Hong_Kong", weekday: "short" });
    return { Sun: "日", Mon: "一", Tue: "二", Wed: "三", Thu: "四", Fri: "五", Sat: "六" }[day];
  }

  function matchesDay(label, today) {
    var s = String(label || "").replace(/\s/g, "");
    if (s === "公眾假期" || s === "PH") return false;
    if (s.indexOf("一至日") !== -1 || /Mon-Sun/i.test(s)) return true;
    var map = { 一: 1, 二: 2, 三: 3, 四: 4, 五: 5, 六: 6, 日: 7 };
    var t = map[today];
    var range = s.match(/([一二三四五六日])至([一二三四五六日])/);
    if (range && t) {
      if (t >= map[range[1]] && t <= map[range[2]]) return true;
    }
    if (s.indexOf(today) !== -1) return true;
    return false;
  }

  function todayHours(hours) {
    var today = weekdayInHK();
    var preferred = (hours || []).filter(function (h) {
      return matchesDay(h.days, today);
    });
    preferred.sort(function (a, b) { return String(a.days).length - String(b.days).length; });
    return preferred[0] || null;
  }

  function field(store, key) {
    var value = store[key];
    if (value && typeof value === "object") return value[lang] || value.zh || "";
    return value || "";
  }

  function render() {
    var q = query.toLowerCase();
    var stores = window.JG_STORES || [];
    var shown = stores.filter(function (s) {
      if (region !== "all" && s.region !== region) return false;
      if (facilities.size) {
        for (var f of facilities) {
          if (!s.facilities || s.facilities.indexOf(f) === -1) return false;
        }
      }
      if (q) {
        var hay = (field(s, "name") + " " + field(s, "address") + " " + (s.name && s.name.zh || "") + " " + (s.name && s.name.en || "") + " " + (s.address && s.address.zh || "") + " " + (s.address && s.address.en || "") + " " + (labels[s.region] || "")).toLowerCase();
        if (hay.indexOf(q) === -1) return false;
      }
      return true;
    });

    var count = document.getElementById("store-count");
    if (count) {
      count.textContent = lang === "en"
        ? labels.shown + " " + shown.length + " " + labels.of + " " + stores.length
        : labels.shown + " " + shown.length + " 間分店（" + labels.of + " " + stores.length + " 間）";
    }
    if (!shown.length) {
      listEl.innerHTML = '<p class="empty">' + labels.empty + "</p>";
      return;
    }
    listEl.innerHTML = shown.map(function (s) {
      var hours = (s.hours && (s.hours[lang] || s.hours.zh)) || [];
      var th = todayHours(hours);
      var hoursLine = th
        ? '<p class="hours"><strong>' + labels.today + " " + th.open + "–" + th.close + "</strong>（" + th.days + "）</p>"
        : "";
      var allHours = hours.map(function (h) { return h.days + " " + h.open + "–" + h.close; }).join("；");
      var badges = [
        s.facilities && s.facilities.indexOf("maze") !== -1 ? '<span class="badge">' + labels.maze + "</span>" : "",
        s.facilities && s.facilities.indexOf("party") !== -1 ? '<span class="badge party">' + labels.party + "</span>" : ""
      ].join("");
      var tel = s.phone_tel ? '<a href="tel:' + s.phone_tel + '">' + labels.call + " " + (s.phone_display || s.phone) + "</a>" : "";
      var map = s.geo ? '<a href="' + s.map_url + '" target="_blank" rel="noopener noreferrer">' + labels.map + "</a>" : "";
      return '<article class="store">' +
        '<h2><a href="' + prefix + s.slug + '/">' + field(s, "name") + "</a></h2>" +
        '<p class="meta">' + (labels[s.region] || "") + " · " + field(s, "address") + "</p>" +
        hoursLine +
        (allHours ? '<p class="hours">' + labels.hours + "：" + allHours + "</p>" : "") +
        (badges ? '<div class="badges">' + badges + "</div>" : "") +
        '<div class="store-actions">' + tel + map +
          '<a href="' + prefix + s.slug + '/">' + labels.detail + "</a>" +
        "</div></article>";
    }).join("");
  }

  fetch(listEl.getAttribute("data-stores"))
    .then(function (r) { return r.json(); })
    .then(function (data) {
      window.JG_STORES = data;
      render();
    })
    .catch(function () {
      listEl.innerHTML = '<p class="empty">' + labels.fail + "</p>";
    });
})();
