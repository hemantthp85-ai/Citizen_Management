/**
 * NCIP - National Civic Intelligence Platform
 * Frontend JavaScript utilities and API client
 */

const API_BASE = 'http://localhost:8000';

// ── Auth helpers ──
const Auth = {
  getToken: () => localStorage.getItem('ncip_token'),
  getUser: () => {
    const u = localStorage.getItem('ncip_user');
    return u ? JSON.parse(u) : null;
  },
  isLoggedIn: () => !!localStorage.getItem('ncip_token'),
  setSession: (data) => {
    localStorage.setItem('ncip_token', data.access_token);
    localStorage.setItem('ncip_user', JSON.stringify({
      id: data.user_id, name: data.user_name, role: data.user_role
    }));
  },
  logout: () => {
    localStorage.removeItem('ncip_token');
    localStorage.removeItem('ncip_user');
    window.location.href = 'login.html';
  }
};

// ── API client ──
const API = {
  async request(method, endpoint, data = null, isForm = false) {
    const headers = {};
    if (!isForm) headers['Content-Type'] = 'application/json';
    const token = Auth.getToken();
    if (token) headers['Authorization'] = `Bearer ${token}`;

    const opts = { method, headers };
    if (data) opts.body = isForm ? data : JSON.stringify(data);

    const res = await fetch(`${API_BASE}${endpoint}`, opts);
    const json = await res.json();
    if (!res.ok) throw new Error(json.detail || 'Request failed');
    return json;
  },
  get: (ep) => API.request('GET', ep),
  post: (ep, data) => API.request('POST', ep, data),
  postForm: (ep, form) => API.request('POST', ep, form, true),
  put: (ep, data) => API.request('PUT', ep, data),
  delete: (ep) => API.request('DELETE', ep),
};

// ── UI helpers ──
function showAlert(container, message, type = 'info') {
  const icons = { success: '✓', error: '✕', info: 'ℹ', warning: '⚠' };
  const el = document.createElement('div');
  el.className = `alert alert-${type}`;
  el.innerHTML = `<span>${icons[type]}</span><span>${message}</span>`;
  const target = typeof container === 'string' ? document.querySelector(container) : container;
  if (target) { target.innerHTML = ''; target.appendChild(el); }
  setTimeout(() => el.remove(), 5000);
  return el;
}

function showLoading(btn, text = 'Loading...') {
  btn._origText = btn.innerHTML;
  btn.innerHTML = `<span class="spinner"></span> ${text}`;
  btn.disabled = true;
}

function hideLoading(btn) {
  btn.innerHTML = btn._origText;
  btn.disabled = false;
}

function formatDate(dateStr) {
  const d = new Date(dateStr);
  return d.toLocaleDateString('en-IN', { day: '2-digit', month: 'short', year: 'numeric' });
}

function getStatusBadge(status) {
  const map = {
    'Pending': 'badge-pending',
    'In Progress': 'badge-progress',
    'Resolved': 'badge-resolved',
    'Rejected': 'badge-rejected',
  };
  return `<span class="badge ${map[status] || 'badge-pending'}">${status}</span>`;
}

function getPriorityBadge(priority) {
  const map = { High: 'badge-high', Medium: 'badge-medium', Low: 'badge-low' };
  return `<span class="badge ${map[priority] || 'badge-medium'}">${priority}</span>`;
}

// ── Nav active state ──
document.addEventListener('DOMContentLoaded', () => {
  const path = window.location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-links a').forEach(a => {
    if (a.getAttribute('href') === path) a.classList.add('active');
  });

  // Update nav based on auth state
  const user = Auth.getUser();
  const navLogin = document.getElementById('nav-login');
  const navDashboard = document.getElementById('nav-dashboard');
  const navLogout = document.getElementById('nav-logout');

  if (user) {
    if (navLogin) navLogin.classList.add('hidden');
    if (navDashboard) {
      navDashboard.classList.remove('hidden');
      navDashboard.href = user.role === 'officer' || user.role === 'admin'
        ? 'officer_dashboard.html' : 'citizen_dashboard.html';
    }
    if (navLogout) {
      navLogout.classList.remove('hidden');
      navLogout.addEventListener('click', Auth.logout);
    }
  } else {
    if (navDashboard) navDashboard.classList.add('hidden');
    if (navLogout) navLogout.classList.add('hidden');
  }
});

// ── Complaint submission form ──
const reportForm = document.getElementById('report-form');
if (reportForm) {
  reportForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const btn = reportForm.querySelector('[type="submit"]');
    showLoading(btn, 'Submitting...');
    const alertBox = document.getElementById('form-alert');

    try {
      const fd = new FormData(reportForm);
      const result = await API.postForm('/complaints/report', fd);
      showAlert(alertBox, `✅ Complaint submitted! Your Ticket ID: ${result.ticket_id}`, 'success');
      reportForm.reset();
      const ticketDisplay = document.getElementById('ticket-result');
      if (ticketDisplay) {
        ticketDisplay.classList.remove('hidden');
        document.getElementById('ticket-id-display').textContent = result.ticket_id;
        document.getElementById('ticket-category').textContent = result.category;
        document.getElementById('ticket-priority').textContent = result.priority;
      }
    } catch (err) {
      showAlert(alertBox, err.message, 'error');
    } finally {
      hideLoading(btn);
    }
  });
}

// ── Login form ──
const loginForm = document.getElementById('login-form');
if (loginForm) {
  loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const btn = loginForm.querySelector('[type="submit"]');
    showLoading(btn, 'Signing in...');
    const alertBox = document.getElementById('login-alert');

    try {
      const data = {
        email: loginForm.email.value,
        password: loginForm.password.value
      };
      const result = await API.post('/auth/login', data);
      Auth.setSession(result);
      const redirect = result.user_role === 'officer' || result.user_role === 'admin'
        ? 'officer_dashboard.html' : 'citizen_dashboard.html';
      window.location.href = redirect;
    } catch (err) {
      showAlert(alertBox, err.message, 'error');
    } finally {
      hideLoading(btn);
    }
  });
}

// ── Register form ──
const registerForm = document.getElementById('register-form');
if (registerForm) {
  registerForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const btn = registerForm.querySelector('[type="submit"]');
    showLoading(btn, 'Creating account...');
    const alertBox = document.getElementById('register-alert');

    try {
      const data = {
        name: registerForm.fullname.value,
        email: registerForm.email.value,
        password: registerForm.password.value,
        role: registerForm.role.value
      };
      const result = await API.post('/auth/register', data);
      Auth.setSession(result);
      window.location.href = result.user_role === 'officer' ? 'officer_dashboard.html' : 'citizen_dashboard.html';
    } catch (err) {
      showAlert(alertBox, err.message, 'error');
    } finally {
      hideLoading(btn);
    }
  });
}

// ── Citizen Dashboard ──
async function loadCitizenDashboard() {
  const user = Auth.getUser();
  if (!user) { window.location.href = 'login.html'; return; }

  const nameEl = document.getElementById('citizen-name');
  if (nameEl) nameEl.textContent = user.name;

  try {
    const complaints = await API.get(`/complaints?email=${user.email || ''}`);
    renderCitizenComplaints(complaints);
  } catch (err) {
    console.error('Failed to load dashboard', err);
  }
}

function renderCitizenComplaints(complaints) {
  const container = document.getElementById('my-complaints');
  if (!container) return;

  const totals = { Pending: 0, 'In Progress': 0, Resolved: 0 };
  complaints.forEach(c => { if (totals[c.status] !== undefined) totals[c.status]++; });

  document.getElementById('stat-pending').textContent = totals['Pending'];
  document.getElementById('stat-progress').textContent = totals['In Progress'];
  document.getElementById('stat-resolved').textContent = totals['Resolved'];
  document.getElementById('stat-total').textContent = complaints.length;

  if (!complaints.length) {
    container.innerHTML = `<div class="text-center text-muted" style="padding:40px">
      No complaints found. <a href="report_issue.html" style="color:var(--accent-cyan)">Report your first issue</a></div>`;
    return;
  }

  container.innerHTML = complaints.map(c => `
    <div class="complaint-card">
      <div class="complaint-card-header">
        <div>
          <div class="complaint-card-title">${c.description.substring(0, 80)}${c.description.length > 80 ? '...' : ''}</div>
          <div class="complaint-card-meta">
            <span class="ticket-id">${c.ticket_id}</span>
            ${getStatusBadge(c.status)}
            ${getPriorityBadge(c.priority)}
            <span class="badge" style="background:rgba(139,154,181,0.1);color:var(--text-secondary)">${c.category}</span>
          </div>
        </div>
      </div>
      <div class="complaint-card-desc">${c.description}</div>
      <div class="complaint-card-footer">
        <span>📍 ${c.location}</span>
        <span>🕐 ${formatDate(c.created_at)}</span>
      </div>
      ${c.officer_notes ? `<div class="alert alert-info" style="margin-top:12px;font-size:12px">
        <span>👮</span> <span><strong>Officer note:</strong> ${c.officer_notes}</span></div>` : ''}
    </div>
  `).join('');
}

// ── Officer Dashboard ──
async function loadOfficerDashboard() {
  try {
    const [complaints, summary] = await Promise.all([
      API.get('/complaints'),
      API.get('/analytics/summary')
    ]);

    // Update stats
    document.getElementById('total-count').textContent = summary.total_complaints;
    document.getElementById('pending-count').textContent = summary.pending;
    document.getElementById('progress-count').textContent = summary.in_progress;
    document.getElementById('resolved-count').textContent = summary.resolved;

    renderOfficerTable(complaints);
  } catch (err) {
    console.error('Officer dashboard error:', err);
  }
}

function renderOfficerTable(complaints) {
  const tbody = document.getElementById('complaints-tbody');
  if (!tbody) return;

  if (!complaints.length) {
    tbody.innerHTML = '<tr><td colspan="7" class="text-center text-muted" style="padding:32px">No complaints found</td></tr>';
    return;
  }

  tbody.innerHTML = complaints.map(c => `
    <tr>
      <td><span class="ticket-id">${c.ticket_id}</span></td>
      <td>${c.citizen_name}</td>
      <td style="max-width:200px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap" title="${c.description}">${c.description}</td>
      <td><span class="badge" style="background:rgba(139,154,181,0.1);color:var(--text-secondary)">${c.category}</span></td>
      <td>${getPriorityBadge(c.priority)}</td>
      <td>${getStatusBadge(c.status)}</td>
      <td>
        <div class="flex gap-2">
          <button class="btn btn-sm btn-secondary" onclick="openUpdateModal(${c.id}, '${c.status}', '${(c.officer_notes||'').replace(/'/g, "\\'")}')">Update</button>
        </div>
      </td>
    </tr>
  `).join('');
}

async function openUpdateModal(id, currentStatus, currentNotes) {
  const modal = document.getElementById('update-modal');
  if (!modal) return;
  modal.classList.remove('hidden');
  modal.dataset.complaintId = id;
  document.getElementById('modal-status').value = currentStatus;
  document.getElementById('modal-notes').value = currentNotes || '';
}

function closeModal() {
  const modal = document.getElementById('update-modal');
  if (modal) modal.classList.add('hidden');
}

async function submitUpdate() {
  const modal = document.getElementById('update-modal');
  const id = modal.dataset.complaintId;
  const status = document.getElementById('modal-status').value;
  const notes = document.getElementById('modal-notes').value;

  try {
    await API.put(`/complaints/update/${id}`, { status, officer_notes: notes });
    showAlert(document.getElementById('officer-alert'), 'Complaint updated successfully', 'success');
    closeModal();
    loadOfficerDashboard();
  } catch (err) {
    showAlert(document.getElementById('officer-alert'), err.message, 'error');
  }
}

// ── Analytics Dashboard ──
async function loadAnalytics() {
  try {
    const [summary, monthly] = await Promise.all([
      API.get('/analytics/summary'),
      API.get('/analytics/monthly')
    ]);

    document.getElementById('an-total').textContent = summary.total_complaints;
    document.getElementById('an-pending').textContent = summary.pending;
    document.getElementById('an-resolved').textContent = summary.resolved;
    document.getElementById('an-progress').textContent = summary.in_progress;

    renderCharts(summary, monthly);
  } catch (err) {
    console.error('Analytics error:', err);
  }
}

function renderCharts(summary, monthly) {
  const chartDefaults = {
    responsive: true,
    plugins: { legend: { labels: { color: '#8b9ab5', font: { family: 'IBM Plex Sans' } } } }
  };

  // Status pie chart
  const statusCtx = document.getElementById('statusChart');
  if (statusCtx) {
    new Chart(statusCtx, {
      type: 'doughnut',
      data: {
        labels: ['Pending', 'In Progress', 'Resolved', 'Rejected'],
        datasets: [{ data: [summary.pending, summary.in_progress, summary.resolved, summary.rejected],
          backgroundColor: ['#ff9800', '#1d6feb', '#00e676', '#f44336'],
          borderColor: '#1a2236', borderWidth: 3 }]
      },
      options: { ...chartDefaults, cutout: '65%' }
    });
  }

  // Priority bar chart
  const priCtx = document.getElementById('priorityChart');
  if (priCtx) {
    new Chart(priCtx, {
      type: 'bar',
      data: {
        labels: Object.keys(summary.priorities),
        datasets: [{
          label: 'Complaints',
          data: Object.values(summary.priorities),
          backgroundColor: ['#f44336', '#ffd600', '#00e676'],
          borderRadius: 6
        }]
      },
      options: { ...chartDefaults, scales: { y: { ticks: { color: '#8b9ab5' }, grid: { color: '#1e2d45' } }, x: { ticks: { color: '#8b9ab5' }, grid: { display: false } } } }
    });
  }

  // Category chart
  const catCtx = document.getElementById('categoryChart');
  if (catCtx) {
    const colors = ['#1d6feb','#00d4ff','#00e676','#ffd600','#ff9800','#f44336','#ab47bc','#26a69a'];
    new Chart(catCtx, {
      type: 'bar',
      data: {
        labels: Object.keys(summary.categories),
        datasets: [{ label: 'Complaints', data: Object.values(summary.categories),
          backgroundColor: colors.slice(0, Object.keys(summary.categories).length), borderRadius: 6 }]
      },
      options: { ...chartDefaults, indexAxis: 'y',
        scales: { y: { ticks: { color: '#8b9ab5' }, grid: { display: false } }, x: { ticks: { color: '#8b9ab5' }, grid: { color: '#1e2d45' } } }
      }
    });
  }

  // Monthly trend line
  const monthCtx = document.getElementById('monthlyChart');
  if (monthCtx) {
    const months = monthly.monthly || {};
    new Chart(monthCtx, {
      type: 'line',
      data: {
        labels: Object.keys(months),
        datasets: [{
          label: 'Complaints',
          data: Object.values(months),
          borderColor: '#1d6feb',
          backgroundColor: 'rgba(29,111,235,0.1)',
          fill: true,
          tension: 0.4,
          pointBackgroundColor: '#1d6feb'
        }]
      },
      options: { ...chartDefaults, scales: { y: { ticks: { color: '#8b9ab5' }, grid: { color: '#1e2d45' } }, x: { ticks: { color: '#8b9ab5' }, grid: { display: false } } } }
    });
  }
}

// ── Chatbot ──
let chatHistory = [];

async function sendChatMessage(message) {
  if (!message.trim()) return;
  appendMessage('user', message);
  chatHistory.push({ role: 'user', content: message });

  const input = document.getElementById('chat-input');
  if (input) input.value = '';

  // Show typing indicator
  const typingId = appendTyping();

  try {
    const result = await API.post('/chatbot/ask', { message });
    removeTyping(typingId);
    appendMessage('bot', result.reply, result.suggestions);
  } catch (err) {
    removeTyping(typingId);
    appendMessage('bot', 'Sorry, I had trouble connecting. Please try again.');
  }
}

function appendMessage(role, text, suggestions = []) {
  const container = document.getElementById('chat-messages');
  if (!container) return;

  const div = document.createElement('div');
  div.className = `message ${role}`;
  div.innerHTML = `
    <div class="msg-avatar ${role}">${role === 'bot' ? '🤖' : '👤'}</div>
    <div>
      <div class="msg-bubble">${text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>').replace(/\n/g, '<br>')}</div>
      ${suggestions.length ? `<div class="chat-suggestions">${suggestions.map(s => `<span class="suggestion-chip" onclick="sendChatMessage('${s}')">${s}</span>`).join('')}</div>` : ''}
    </div>
  `;
  container.appendChild(div);
  container.scrollTop = container.scrollHeight;
}

let typingCounter = 0;
function appendTyping() {
  const id = 'typing-' + (++typingCounter);
  const container = document.getElementById('chat-messages');
  if (!container) return id;
  const div = document.createElement('div');
  div.className = 'message bot'; div.id = id;
  div.innerHTML = `<div class="msg-avatar bot">🤖</div><div class="msg-bubble" style="color:var(--text-muted)">
    <span class="spinner" style="width:12px;height:12px"></span> Thinking...</div>`;
  container.appendChild(div);
  container.scrollTop = container.scrollHeight;
  return id;
}
function removeTyping(id) {
  const el = document.getElementById(id);
  if (el) el.remove();
}

// Initialize pages
document.addEventListener('DOMContentLoaded', () => {
  const page = window.location.pathname.split('/').pop();

  if (page === 'citizen_dashboard.html') loadCitizenDashboard();
  if (page === 'officer_dashboard.html') loadOfficerDashboard();
  if (page === 'analytics.html') loadAnalytics();

  if (page === 'chatbot.html') {
    // Welcome message
    setTimeout(() => {
      appendMessage('bot',
        'Hello! 👋 I\'m your NCIP civic assistant.\n\nI can help you report complaints, track status, or answer questions about civic services.\n\nWhat can I help you with today?',
        ['Report a complaint', 'Check complaint status', 'Pothole issue', 'Garbage problem']
      );
    }, 500);

    const input = document.getElementById('chat-input');
    const sendBtn = document.getElementById('send-btn');
    if (input) input.addEventListener('keypress', e => { if (e.key === 'Enter') sendChatMessage(input.value); });
    if (sendBtn) sendBtn.addEventListener('click', () => sendChatMessage(input.value));
  }

  // Filter controls on officer dashboard
  const filterStatus = document.getElementById('filter-status');
  const filterPriority = document.getElementById('filter-priority');
  const filterCategory = document.getElementById('filter-category');

  async function applyFilters() {
    const params = new URLSearchParams();
    if (filterStatus?.value) params.set('status', filterStatus.value);
    if (filterPriority?.value) params.set('priority', filterPriority.value);
    if (filterCategory?.value) params.set('category', filterCategory.value);
    try {
      const complaints = await API.get(`/complaints?${params}`);
      renderOfficerTable(complaints);
    } catch (err) { console.error(err); }
  }

  if (filterStatus) filterStatus.addEventListener('change', applyFilters);
  if (filterPriority) filterPriority.addEventListener('change', applyFilters);
  if (filterCategory) filterCategory.addEventListener('change', applyFilters);
});
