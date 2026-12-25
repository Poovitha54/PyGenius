/* ==========================================================================
   PyGenius — Main Frontend Script
   Handles: chat, theme, sidebar, topic modal, learn page, copy-code, toast
   ========================================================================== */

"use strict";

// ---------------------------------------------------------------------------
// 1. THEME MANAGER
// ---------------------------------------------------------------------------
const ThemeManager = (() => {
  const STORAGE_KEY = "pygenius-theme";

  function init() {
    const saved = localStorage.getItem(STORAGE_KEY) || "dark";
    apply(saved);
  }

  function apply(theme) {
    document.body.classList.toggle("light-mode", theme === "light");
    localStorage.setItem(STORAGE_KEY, theme);
    updateIcon(theme);
  }

  function toggle() {
    const current = localStorage.getItem(STORAGE_KEY) || "dark";
    apply(current === "dark" ? "light" : "dark");
  }

  function updateIcon(theme) {
    const icon = document.getElementById("theme-icon");
    if (!icon) return;
    icon.className = theme === "dark" ? "fa-solid fa-moon" : "fa-solid fa-sun";
  }

  return { init, toggle };
})();

// ---------------------------------------------------------------------------
// 2. TOAST NOTIFICATIONS
// ---------------------------------------------------------------------------
const Toast = (() => {
  let activeToast = null;

  function show(message, type = "info", duration = 3000) {
    if (activeToast) activeToast.remove();

    const toast = document.createElement("div");
    toast.className = `toast ${type}`;

    const icons = { success: "fa-circle-check", error: "fa-circle-xmark", info: "fa-circle-info" };
    toast.innerHTML = `<i class="fa-solid ${icons[type] || icons.info}"></i> ${message}`;
    document.body.appendChild(toast);
    activeToast = toast;

    setTimeout(() => {
      toast.style.animation = "toastIn 0.3s var(--ease) reverse both";
      setTimeout(() => toast.remove(), 300);
    }, duration);
  }

  return { show };
})();

// ---------------------------------------------------------------------------
// 3. CHAT ENGINE
// ---------------------------------------------------------------------------
const ChatEngine = (() => {
  const API_URL = "/api/chat";
  let sessionId = null;
  let isLoading = false;
  let messageCount = 0;

  // ---- DOM refs (resolved lazily so non-chat pages don't error) ----
  const el = () => ({
    messages:      document.getElementById("messages"),
    input:         document.getElementById("chat-input"),
    sendBtn:       document.getElementById("send-btn"),
    welcome:       document.getElementById("welcome-screen"),
    historyList:   document.getElementById("history-list"),
  });

  // ---- Helpers ----
  function getTimestamp() {
    return new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
  }

  function escapeHtml(text) {
    return text
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function hideWelcome() {
    const w = el().welcome;
    if (w && w.style.display !== "none") {
      w.style.opacity = "0";
      w.style.transition = "opacity 0.3s";
      setTimeout(() => { if (w) w.style.display = "none"; }, 300);
    }
  }

  function scrollToBottom() {
    const c = el().messages;
    if (c) {
      requestAnimationFrame(() => {
        c.scrollTo({ top: c.scrollHeight, behavior: "smooth" });
      });
    }
  }

  function setLoading(state) {
    isLoading = state;
    const btn = el().sendBtn;
    const input = el().input;
    if (btn)   btn.disabled = state;
    if (input) input.disabled = state;
  }

  // ---- Render helpers ----
  function addCopyButtons(container) {
    container.querySelectorAll("pre").forEach(pre => {
      if (pre.querySelector(".copy-btn")) return; // already added
      const btn = document.createElement("button");
      btn.className = "copy-btn";
      btn.innerHTML = '<i class="fa-regular fa-copy"></i> Copy';
      btn.addEventListener("click", () => copyCode(btn, pre));
      pre.style.position = "relative";
      pre.appendChild(btn);
    });
  }

  function copyCode(btn, pre) {
    const code = pre.querySelector("code");
    const text = code ? code.innerText : pre.innerText;
    navigator.clipboard.writeText(text).then(() => {
      btn.innerHTML = '<i class="fa-solid fa-check"></i> Copied!';
      btn.classList.add("copied");
      setTimeout(() => {
        btn.innerHTML = '<i class="fa-regular fa-copy"></i> Copy';
        btn.classList.remove("copied");
      }, 2000);
    }).catch(() => Toast.show("Could not copy to clipboard.", "error"));
  }

  function highlightCode(container) {
    if (window.hljs) {
      container.querySelectorAll("pre code").forEach(block => {
        // Add Python class if no language class set
        if (!block.className) block.classList.add("language-python");
        window.hljs.highlightElement(block);
      });
    }
  }

  // ---- Message rendering ----
  function appendUserMessage(text) {
    const { messages } = el();
    if (!messages) return;
    hideWelcome();

    const div = document.createElement("div");
    div.className = "message user";
    div.innerHTML = `
      <div class="msg-avatar user-av">
        <i class="fa-solid fa-user"></i>
      </div>
      <div class="msg-content">
        <div class="msg-bubble">${escapeHtml(text)}</div>
        <div class="msg-meta">${getTimestamp()}</div>
      </div>`;
    messages.appendChild(div);
    scrollToBottom();
    messageCount++;

    // Update sidebar history
    addHistoryItem(text);
  }

  function appendBotMessage(html, topic, found) {
    const { messages } = el();
    if (!messages) return;

    const div = document.createElement("div");
    div.className = "message bot";
    div.innerHTML = `
      <div class="msg-avatar bot-av">🐍</div>
      <div class="msg-content">
        <div class="msg-bubble">${html}</div>
        <div class="msg-meta">
          ${getTimestamp()}
          ${found && topic ? `<span class="msg-topic"><i class="fa-solid fa-tag"></i> ${topic}</span>` : ""}
        </div>
      </div>`;

    messages.appendChild(div);

    // Post-process code blocks
    const bubble = div.querySelector(".msg-bubble");
    highlightCode(bubble);
    addCopyButtons(bubble);
    scrollToBottom();
    messageCount++;
  }

  function showTypingIndicator() {
    const { messages } = el();
    if (!messages) return null;

    const div = document.createElement("div");
    div.className = "typing-indicator";
    div.id = "typing-indicator";
    div.innerHTML = `
      <div class="msg-avatar bot-av" style="width:36px;height:36px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:1rem;">🐍</div>
      <div class="typing-bubble">
        <div class="typing-dot"></div>
        <div class="typing-dot"></div>
        <div class="typing-dot"></div>
      </div>`;
    messages.appendChild(div);
    scrollToBottom();
    return div;
  }

  function removeTypingIndicator() {
    const el = document.getElementById("typing-indicator");
    if (el) el.remove();
  }

  function addHistoryItem(text) {
    const list = el().historyList;
    if (!list) return;

    // Remove "no history" placeholder
    const placeholder = list.querySelector("div");
    if (placeholder && placeholder.textContent.includes("No history")) placeholder.remove();

    const item = document.createElement("div");
    item.className = "history-item";
    item.innerHTML = `<i class="fa-regular fa-message"></i><span class="history-text">${escapeHtml(text.substring(0, 45))}${text.length > 45 ? "…" : ""}</span>`;
    item.onclick = () => {
      const input = el().input;
      if (input) {
        input.value = text;
        input.focus();
      }
    };
    list.insertBefore(item, list.firstChild);
  }

  // ---- Core send ----
  async function send(question) {
    if (!question || !question.trim() || isLoading) return;
    question = question.trim();

    const { input, sendBtn } = el();
    if (input) input.value = "";
    autoResizeTextarea(input);

    appendUserMessage(question);
    setLoading(true);

    const typingEl = showTypingIndicator();

    // Simulate a small thinking delay for UX
    await new Promise(r => setTimeout(r, 600 + Math.random() * 400));

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question, session_id: sessionId })
      });

      if (!response.ok) throw new Error(`HTTP ${response.status}`);

      const data = await response.json();
      sessionId = data.session_id || sessionId;

      removeTypingIndicator();
      appendBotMessage(data.answer, data.topic, data.found);

      // Refresh live stats on homepage
      refreshStats();

    } catch (err) {
      console.error("Chat error:", err);
      removeTypingIndicator();
      appendBotMessage(
        `<p>⚠️ Sorry, I couldn't connect to the server. Please make sure the Flask app is running and try again.</p><p style="font-size:0.8rem;color:var(--text-muted);">Error: ${escapeHtml(err.message)}</p>`,
        null, false
      );
      Toast.show("Connection error. Is Flask running?", "error");
    } finally {
      setLoading(false);
      if (input) input.focus();
    }
  }

  async function refreshStats() {
    try {
      const r = await fetch("/api/stats");
      const d = await r.json();
      const el = document.getElementById("stat-questions");
      if (el) {
        animateCounter(el, parseInt(el.textContent) || 0, d.total_questions);
      }
    } catch (_) {}
  }

  function animateCounter(el, from, to) {
    if (from === to) return;
    const duration = 800;
    const start = performance.now();
    function step(now) {
      const progress = Math.min((now - start) / duration, 1);
      el.textContent = Math.floor(from + (to - from) * easeOut(progress));
      if (progress < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  function easeOut(t) { return 1 - Math.pow(1 - t, 3); }

  function clear() {
    const { messages, welcome } = el();
    if (!messages) return;

    // Remove all messages except welcome screen
    const kids = Array.from(messages.children);
    kids.forEach(k => { if (k.id !== "welcome-screen") k.remove(); });

    // Restore welcome screen
    if (welcome) {
      welcome.style.display = "";
      welcome.style.opacity = "1";
    }

    messageCount = 0;
    sessionId = null;

    // Clear server history
    fetch("/api/history", {
      method: "DELETE",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({})
    }).catch(() => {});

    Toast.show("Conversation cleared.", "success");
  }

  // ---- Init ----
  function init() {
    const { input, sendBtn } = el();
    if (!input) return; // not on chat page

    // Auto-grow textarea
    input.addEventListener("input", () => autoResizeTextarea(input));

    // Send on Enter (Shift+Enter = newline)
    input.addEventListener("keydown", e => {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        send(input.value);
      }
    });

    // Send button click
    if (sendBtn) sendBtn.addEventListener("click", () => send(input.value));

    // Clear chat button
    const clearBtn = document.getElementById("clear-chat-btn");
    if (clearBtn) clearBtn.addEventListener("click", () => {
      if (messageCount === 0) { Toast.show("No messages to clear.", "info"); return; }
      if (confirm("Clear this conversation?")) clear();
    });

    // New chat button
    const newChatBtn = document.getElementById("new-chat-btn");
    if (newChatBtn) newChatBtn.addEventListener("click", () => {
      clear();
      input.focus();
    });

    input.focus();
  }

  return { init, send, clear };
})();

// ---------------------------------------------------------------------------
// 4. SIDEBAR MANAGER
// ---------------------------------------------------------------------------
const SidebarManager = (() => {
  function toggle() {
    const sidebar  = document.getElementById("sidebar");
    const overlay  = document.getElementById("sidebar-overlay");
    if (!sidebar) return;

    const isMobile = window.innerWidth <= 768;
    if (isMobile) {
      const open = sidebar.classList.toggle("open");
      if (overlay) overlay.style.display = open ? "block" : "none";
    } else {
      sidebar.classList.toggle("collapsed");
    }
  }

  function close() {
    const sidebar = document.getElementById("sidebar");
    const overlay = document.getElementById("sidebar-overlay");
    if (sidebar) sidebar.classList.remove("open");
    if (overlay) overlay.style.display = "none";
  }

  function init() {
    const toggleBtn = document.getElementById("sidebar-toggle");
    if (toggleBtn) toggleBtn.addEventListener("click", toggle);
  }

  return { init, toggle, close };
})();

// Expose closeSidebar globally for inline onclick
function closeSidebar() { SidebarManager.close(); }

// ---------------------------------------------------------------------------
// 5. TOPIC HELPER (chat page — click topic in sidebar)
// ---------------------------------------------------------------------------
function askTopic(topicKey) {
  const question = `What is ${topicKey}?`;
  const input = document.getElementById("chat-input");
  if (input) {
    input.value = question;
    ChatEngine.send(question);
  }
  // Close sidebar on mobile
  if (window.innerWidth <= 768) SidebarManager.close();
}

// ---------------------------------------------------------------------------
// 6. SUGGESTED QUESTION (chat page)
// ---------------------------------------------------------------------------
function sendSuggested(question) {
  ChatEngine.send(question);
}

// ---------------------------------------------------------------------------
// 7. LEARN PAGE — Filter, Search, Modal
// ---------------------------------------------------------------------------
const LearnPage = (() => {

  // ---- Filter by category ----
  function filterTopics(category, btn) {
    // Update active tab
    document.querySelectorAll(".filter-tab").forEach(t => t.classList.remove("active"));
    if (btn) btn.classList.add("active");

    const sections = document.querySelectorAll(".category-section");
    sections.forEach(sec => {
      if (category === "all" || sec.dataset.category === category) {
        sec.style.display = "";
      } else {
        sec.style.display = "none";
      }
    });

    // Clear search when switching filters
    const searchInput = document.getElementById("topic-search");
    if (searchInput) searchInput.value = "";
    document.getElementById("search-clear").style.display = "none";
    document.querySelectorAll(".topic-card").forEach(c => c.style.display = "");
    document.getElementById("no-results").style.display = "none";
  }

  // ---- Search ----
  function initSearch() {
    const input = document.getElementById("topic-search");
    const clearBtn = document.getElementById("search-clear");
    if (!input) return;

    // Focus ring on wrapper
    const wrapper = document.getElementById("search-wrapper");
    input.addEventListener("focus", () => { if (wrapper) wrapper.style.borderColor = "var(--border-accent)"; });
    input.addEventListener("blur",  () => { if (wrapper) wrapper.style.borderColor = ""; });

    input.addEventListener("input", () => {
      const q = input.value.trim().toLowerCase();
      if (clearBtn) clearBtn.style.display = q ? "block" : "none";
      searchTopics(q);
    });
  }

  function searchTopics(query) {
    const cards    = document.querySelectorAll(".topic-card");
    const sections = document.querySelectorAll(".category-section");
    const noResult = document.getElementById("no-results");
    let visible = 0;

    // Reset category filters
    sections.forEach(s => s.style.display = "");
    document.querySelectorAll(".filter-tab").forEach(t => t.classList.remove("active"));
    const allTab = document.querySelector('[data-filter="all"]');
    if (allTab) allTab.classList.add("active");

    cards.forEach(card => {
      const title = (card.dataset.title || "").toLowerCase();
      const key   = (card.dataset.key   || "").toLowerCase();
      const match = !query || title.includes(query) || key.includes(query);
      card.style.display = match ? "" : "none";
      if (match) visible++;
    });

    // Hide sections that have no visible cards
    sections.forEach(sec => {
      const anyVisible = Array.from(sec.querySelectorAll(".topic-card")).some(c => c.style.display !== "none");
      sec.style.display = anyVisible ? "" : "none";
    });

    if (noResult) noResult.style.display = visible === 0 ? "block" : "none";
  }

  // ---- Topic Modal ----
  async function openModal(key) {
    const modal = document.getElementById("topic-modal");
    const title = document.getElementById("modal-title");
    const cat   = document.getElementById("modal-category");
    const body  = document.getElementById("modal-body");
    const askBtn= document.getElementById("modal-ask-btn");
    if (!modal) return;

    // Show modal with loading state
    title.textContent = "Loading…";
    body.innerHTML = '<div style="display:flex;justify-content:center;padding:3rem;"><div class="spinner"></div></div>';
    modal.classList.add("open");
    document.body.style.overflow = "hidden";

    try {
      const r = await fetch("/api/topics");
      const d = await r.json();
      const topic = d.topics.find(t => t.key === key);

      if (!topic) throw new Error("Topic not found");

      // Now fetch the full answer via chat API
      const chatR = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: `What is ${key}?` })
      });
      const chatD = await chatR.json();

      title.textContent = topic.title;
      cat.innerHTML = `<i class="fa-solid fa-tag"></i> ${topic.category} · ${topic.difficulty}`;
      body.innerHTML = chatD.answer || "<p>No content available.</p>";

      // Syntax highlight
      if (window.hljs) {
        body.querySelectorAll("pre code").forEach(block => {
          if (!block.className) block.classList.add("language-python");
          window.hljs.highlightElement(block);
        });
      }

      // Add copy buttons to modal code blocks
      body.querySelectorAll("pre").forEach(pre => {
        const btn = document.createElement("button");
        btn.className = "copy-btn";
        btn.innerHTML = '<i class="fa-regular fa-copy"></i> Copy';
        btn.addEventListener("click", () => {
          const code = pre.querySelector("code");
          const text = code ? code.innerText : pre.innerText;
          navigator.clipboard.writeText(text).then(() => {
            btn.innerHTML = '<i class="fa-solid fa-check"></i> Copied!';
            btn.classList.add("copied");
            setTimeout(() => {
              btn.innerHTML = '<i class="fa-regular fa-copy"></i> Copy';
              btn.classList.remove("copied");
            }, 2000);
          });
        });
        pre.style.position = "relative";
        pre.appendChild(btn);
      });

      if (askBtn) askBtn.href = `/chat?q=${encodeURIComponent("What is " + key + "?")}`;

    } catch (err) {
      body.innerHTML = `<p style="color:var(--accent-pink);">⚠️ Could not load topic: ${err.message}</p>`;
    }
  }

  function closeModal() {
    const modal = document.getElementById("topic-modal");
    if (modal) modal.classList.remove("open");
    document.body.style.overflow = "";
  }

  function closeModalOutside(e) {
    if (e.target === document.getElementById("topic-modal")) closeModal();
  }

  function init() {
    if (!document.querySelector(".learn-page")) return;
    initSearch();

    // Keyboard close
    document.addEventListener("keydown", e => {
      if (e.key === "Escape") closeModal();
    });
  }

  return { init, filterTopics, openModal, closeModal, closeModalOutside };
})();

// Expose functions needed by inline HTML attributes
function filterTopics(cat, btn) { LearnPage.filterTopics(cat, btn); }
function openTopicModal(key)    { LearnPage.openModal(key); }
function closeTopicModal()      { LearnPage.closeModal(); }
function closeModalOutside(e)   { LearnPage.closeModalOutside(e); }

function clearSearch() {
  const input = document.getElementById("topic-search");
  if (input) {
    input.value = "";
    input.dispatchEvent(new Event("input"));
    input.focus();
  }
  const clearBtn = document.getElementById("search-clear");
  if (clearBtn) clearBtn.style.display = "none";
}

// ---------------------------------------------------------------------------
// 8. NAVBAR HELPERS
// ---------------------------------------------------------------------------
const NavManager = (() => {
  function init() {
    // Hamburger
    const hamburger = document.getElementById("hamburger");
    const mobileMenu = document.getElementById("mobile-menu");
    if (hamburger && mobileMenu) {
      hamburger.addEventListener("click", () => mobileMenu.classList.toggle("open"));
      // Close on outside click
      document.addEventListener("click", e => {
        if (!hamburger.contains(e.target) && !mobileMenu.contains(e.target)) {
          mobileMenu.classList.remove("open");
        }
      });
    }

    // Theme toggle
    const themeBtn = document.getElementById("theme-toggle");
    if (themeBtn) themeBtn.addEventListener("click", () => ThemeManager.toggle());
  }

  return { init };
})();

// ---------------------------------------------------------------------------
// 9. TEXTAREA AUTO-RESIZE
// ---------------------------------------------------------------------------
function autoResizeTextarea(textarea) {
  if (!textarea) return;
  textarea.style.height = "auto";
  const max = 120;
  textarea.style.height = Math.min(textarea.scrollHeight, max) + "px";
}

// ---------------------------------------------------------------------------
// 10. SCROLL ANIMATIONS (Intersection Observer)
// ---------------------------------------------------------------------------
function initScrollAnimations() {
  const targets = document.querySelectorAll(
    ".feature-card, .topic-card, .about-block, .stat-item"
  );
  if (!targets.length || !window.IntersectionObserver) return;

  const observer = new IntersectionObserver(
    entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.style.opacity = "1";
          entry.target.style.transform = "translateY(0)";
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.1, rootMargin: "0px 0px -40px 0px" }
  );

  targets.forEach(el => {
    el.style.opacity = "0";
    el.style.transform = "translateY(28px)";
    el.style.transition = "opacity 0.5s var(--ease), transform 0.5s var(--ease)";
    observer.observe(el);
  });
}

// ---------------------------------------------------------------------------
// 11. COUNTER ANIMATION (homepage stats)
// ---------------------------------------------------------------------------
function initCounters() {
  const counters = document.querySelectorAll(".stat-num");
  if (!counters.length) return;

  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      const raw = el.textContent.trim();

      // Only animate pure numbers
      if (/^\d+$/.test(raw)) {
        const target = parseInt(raw, 10);
        const duration = 1200;
        const start = performance.now();
        function step(now) {
          const p = Math.min((now - start) / duration, 1);
          const ease = 1 - Math.pow(1 - p, 3);
          el.textContent = Math.floor(target * ease);
          if (p < 1) requestAnimationFrame(step);
          else el.textContent = target;
        }
        requestAnimationFrame(step);
      }
      observer.unobserve(el);
    });
  }, { threshold: 0.5 });

  counters.forEach(c => observer.observe(c));
}

// ---------------------------------------------------------------------------
// 12. ACTIVE NAV LINK HIGHLIGHT
// ---------------------------------------------------------------------------
function highlightActiveNav() {
  const path = window.location.pathname;
  document.querySelectorAll(".nav-links a, .mobile-menu a").forEach(a => {
    const href = a.getAttribute("href");
    a.classList.toggle("active",
      href === path ||
      (href === "/" && path === "/") ||
      (href !== "/" && path.startsWith(href))
    );
  });
}

// ---------------------------------------------------------------------------
// 13. MAIN INIT
// ---------------------------------------------------------------------------
document.addEventListener("DOMContentLoaded", () => {
  // Always run
  ThemeManager.init();
  NavManager.init();
  highlightActiveNav();
  initScrollAnimations();
  initCounters();

  // Page-specific
  ChatEngine.init();
  SidebarManager.init();
  LearnPage.init();

  // Apply hljs to any static pre>code blocks already in the page
  if (window.hljs) {
    document.querySelectorAll("pre code").forEach(block => {
      if (!block.className) block.classList.add("language-python");
      window.hljs.highlightElement(block);
    });
  }
});

// ---------------------------------------------------------------------------
// 14. EXPOSE sendMessage as global alias (used by chat.html inline script)
// ---------------------------------------------------------------------------
window.sendMessage = () => {
  const input = document.getElementById("chat-input");
  if (input) ChatEngine.send(input.value);
};
