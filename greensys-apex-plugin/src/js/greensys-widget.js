(function () {
  "use strict";

  var GS = {
    backendUrl: "",
    ticketUrl: "",
    apexUser: "",
    selectedModule: "",

    init: function (config) {
      this.backendUrl = (config.backendUrl || "").replace(/\/$/, "");
      this.ticketUrl = config.ticketUrl || "#";
      this.apexUser = config.apexUser || "";
      this._render();
      this._bindTrigger();
    },

    _render: function () {
      var html = [
        '<div id="gs-trigger" class="gs-trigger" role="button" aria-label="GreenSys Assistant" tabindex="0">',
        '  <svg class="gs-trigger-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">',
        '    <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
        "  </svg>",
        "</div>",
        '<div id="gs-panel" class="gs-panel gs-hidden" role="dialog" aria-label="GreenSys Digital Assistant">',
        '  <div class="gs-panel-header">',
        '    <span class="gs-panel-title">GreenSys Assistant</span>',
        '    <button class="gs-close-btn" id="gs-close" aria-label="Đóng" type="button">&#10005;</button>',
        "  </div>",
        '  <div class="gs-panel-body" id="gs-body"></div>',
        "</div>",
      ].join("");
      var container = document.createElement("div");
      container.className = "gs-container";
      container.innerHTML = html;
      document.body.appendChild(container);
    },

    _bindTrigger: function () {
      var self = this;
      document.getElementById("gs-trigger").addEventListener("click", function () {
        self._togglePanel();
      });
      document.getElementById("gs-trigger").addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") self._togglePanel();
      });
      document.getElementById("gs-close").addEventListener("click", function () {
        self._closePanel();
      });
    },

    _togglePanel: function () {
      var panel = document.getElementById("gs-panel");
      if (panel.classList.contains("gs-hidden")) {
        panel.classList.remove("gs-hidden");
        this._showModuleMenu();
      } else {
        this._closePanel();
      }
    },

    _closePanel: function () {
      document.getElementById("gs-panel").classList.add("gs-hidden");
    },

    // ── Screen: Module selection ────────────────────────────────────────────
    _showModuleMenu: function () {
      var self = this;
      this.selectedModule = "";
      var body = document.getElementById("gs-body");
      body.innerHTML = [
        '<div class="gs-section-title">Ch&#7885;n module h&#7895; tr&#7907;</div>',
        '<div class="gs-module-list">',
        '  <button class="gs-module-btn" data-module="san_xuat" type="button">',
        '    <span class="gs-module-icon">&#x1F3ED;</span> S&#7843;n xu&#7845;t',
        "  </button>",
        '  <button class="gs-module-btn" data-module="crm" type="button">',
        '    <span class="gs-module-icon">&#x1F91D;</span> CRM',
        "  </button>",
        "</div>",
        this._ticketBtnHtml(),
      ].join("");
      body.querySelectorAll(".gs-module-btn").forEach(function (btn) {
        btn.addEventListener("click", function () {
          self._loadQuestions(btn.dataset.module);
        });
      });
      this._bindTicketBtn(body);
    },

    // ── Screen: Question list ───────────────────────────────────────────────
    _loadQuestions: function (module) {
      var self = this;
      this.selectedModule = module;
      var body = document.getElementById("gs-body");
      body.innerHTML = this._loadingHtml("&#272;ang t&#7843;i c&#226;u h&#7887;i...");

      fetch(this.backendUrl + "/api/v1/questions?module=" + encodeURIComponent(module), {
        headers: { "X-Apex-User": this.apexUser },
      })
        .then(function (r) { return r.json(); })
        .then(function (data) {
          if (data.error) { self._showEdgeState(); return; }
          self._renderQuestions(data.questions || [], module);
        })
        .catch(function () { self._showEdgeState(); });
    },

    _renderQuestions: function (questions, module) {
      var self = this;
      var moduleName = module === "san_xuat" ? "&#x1F3ED; S&#7843;n xu&#7845;t" : "&#x1F91D; CRM";
      var body = document.getElementById("gs-body");

      var items = questions.length
        ? questions.map(function (q) {
            return (
              '<button class="gs-question-btn" data-id="' +
              self._esc(q.id) +
              '" data-text="' +
              self._esc(q.text) +
              '" type="button">' +
              self._esc(q.text) +
              "</button>"
            );
          }).join("")
        : '<div class="gs-empty">Ch&#432;a c&#243; c&#226;u h&#7887;i n&#224;o cho module n&#224;y.</div>';

      body.innerHTML = [
        '<div class="gs-breadcrumb">',
        '  <button class="gs-back-btn" id="gs-back" type="button">&#8592; Quay l&#7841;i</button>',
        '  <span class="gs-breadcrumb-label">' + moduleName + "</span>",
        "</div>",
        '<div class="gs-section-title">C&#226;u h&#7887;i th&#432;&#7901;ng g&#7863;p</div>',
        '<div class="gs-question-list">' + items + "</div>",
        this._ticketBtnHtml(),
      ].join("");

      body.querySelectorAll(".gs-question-btn").forEach(function (btn) {
        btn.addEventListener("click", function () {
          self._askQuestion(btn.dataset.id, btn.dataset.text);
        });
      });
      document.getElementById("gs-back").addEventListener("click", function () {
        self._showModuleMenu();
      });
      this._bindTicketBtn(body);
    },

    // ── Screen: Answer ──────────────────────────────────────────────────────
    _askQuestion: function (questionId, questionText) {
      var self = this;
      var body = document.getElementById("gs-body");
      body.innerHTML = this._loadingHtml("GreenSys &#273;ang x&#7917; l&#253;...");

      fetch(this.backendUrl + "/api/v1/query", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-Apex-User": this.apexUser,
        },
        body: JSON.stringify({
          question_id: questionId,
          question_text: questionText,
          module: this.selectedModule,
          apex_user: this.apexUser,
        }),
      })
        .then(function (r) { return r.json(); })
        .then(function (data) {
          if (data.error || data.fallback_to_ticket) {
            self._showEdgeState(data.error ? data.error.message : "");
            return;
          }
          self._renderAnswer(questionText, data);
        })
        .catch(function () { self._showEdgeState(); });
    },

    _renderAnswer: function (questionText, data) {
      var self = this;
      var body = document.getElementById("gs-body");

      var actionBtns = (data.action_buttons || []).map(function (b) {
        return (
          '<button class="gs-action-btn" data-url="' +
          self._esc(b.apex_url) +
          '" type="button">' +
          self._esc(b.label) +
          "</button>"
        );
      }).join("");

      var suggestedBtns = (data.suggested_questions || []).map(function (q) {
        return (
          '<button class="gs-question-btn" data-id="' +
          self._esc(q.id) +
          '" data-text="' +
          self._esc(q.text) +
          '" type="button">' +
          self._esc(q.text) +
          "</button>"
        );
      }).join("");

      body.innerHTML = [
        '<div class="gs-breadcrumb">',
        '  <button class="gs-back-btn" id="gs-back-qs" type="button">&#8592; C&#226;u h&#7887;i kh&#225;c</button>',
        "</div>",
        '<div class="gs-question-label">' + self._esc(questionText) + "</div>",
        '<div class="gs-answer">' + data.answer_html + "</div>",
        actionBtns
          ? '<div class="gs-action-group"><div class="gs-section-title">Th&#7921;c hi&#7879;n ngay</div>' + actionBtns + "</div>"
          : "",
        suggestedBtns
          ? '<div class="gs-suggested"><div class="gs-section-title">C&#226;u h&#7887;i li&#234;n quan</div>' + suggestedBtns + "</div>"
          : "",
        this._ticketBtnHtml(),
      ].join("");

      body.querySelectorAll(".gs-action-btn").forEach(function (btn) {
        btn.addEventListener("click", function () {
          window.open(btn.dataset.url, "_blank");
        });
      });
      body.querySelectorAll(".gs-question-btn").forEach(function (btn) {
        btn.addEventListener("click", function () {
          self._askQuestion(btn.dataset.id, btn.dataset.text);
        });
      });
      document.getElementById("gs-back-qs").addEventListener("click", function () {
        self._loadQuestions(self.selectedModule);
      });
      this._bindTicketBtn(body);
    },

    // ── Screen: Edge / error state ──────────────────────────────────────────
    _showEdgeState: function (message) {
      var self = this;
      var body = document.getElementById("gs-body");
      var msg = message || "T&#244;i kh&#244;ng t&#236;m th&#7845;y th&#244;ng tin v&#7873; v&#7845;n &#273;&#7873; n&#224;y. Vui l&#242;ng t&#7841;o ticket Support &#273;&#7875; &#273;&#432;&#7907;c h&#7895; tr&#7907;.";
      body.innerHTML = [
        '<div class="gs-breadcrumb">',
        '  <button class="gs-back-btn" id="gs-back-edge" type="button">&#8592; Quay l&#7841;i</button>',
        "</div>",
        '<div class="gs-edge-state">',
        '  <div class="gs-edge-icon">&#128269;</div>',
        '  <div class="gs-edge-message">' + this._esc(msg) + "</div>",
        "</div>",
        this._ticketBtnHtml(),
      ].join("");
      document.getElementById("gs-back-edge").addEventListener("click", function () {
        self._showModuleMenu();
      });
      this._bindTicketBtn(body);
    },

    // ── Helpers ─────────────────────────────────────────────────────────────
    _ticketBtnHtml: function () {
      return '<div class="gs-ticket-wrap"><button class="gs-ticket-btn" id="gs-ticket-btn" type="button">T&#7841;o ticket Support</button></div>';
    },

    _bindTicketBtn: function (container) {
      var self = this;
      var btn = container.querySelector("#gs-ticket-btn");
      if (btn) {
        btn.addEventListener("click", function () {
          window.open(self.ticketUrl, "_blank");
        });
      }
    },

    _loadingHtml: function (message) {
      return (
        '<div class="gs-loading">' +
        '<div class="gs-spinner"></div>' +
        '<div class="gs-loading-text">' + message + "</div>" +
        "</div>"
      );
    },

    _esc: function (str) {
      return String(str || "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
    },
  };

  window.GreenSysWidget = GS;
})();
