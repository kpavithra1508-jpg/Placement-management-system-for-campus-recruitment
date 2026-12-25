class DashboardView {
  constructor(app) {
    this.app = app;
    this.stats = null;
  }

  async onMount() {
    try {
      this.stats = await window.api.getDashboardStats();
      this.updateStatsUI();
    } catch (e) {
      console.error("Failed to fetch stats", e);
    }
  }

  updateStatsUI() {
    const s = this.stats;
    if (!s) return;
    
    document.getElementById('stat-students').textContent = s.totalStudents || 0;
    document.getElementById('stat-placed').textContent = s.placedStudents || 0;
    document.getElementById('stat-companies').textContent = s.activeCompanies || 0;
    document.getElementById('stat-offers').textContent = s.offersGenerated || 0;
  }

  render() {
    const container = document.createElement('div');
    container.className = 'dashboard-layout animate-fade-in';
    
    const userRole = this.app.currentUser ? this.app.currentUser.role : 'User';
    const userEmail = this.app.currentUser ? this.app.currentUser.email : '';

    container.innerHTML = `
      <aside class="sidebar">
        <div class="mb-4 text-center">
          <div style="width: 64px; height: 64px; border-radius: 50%; background: var(--accent-primary); display: flex; align-items: center; justify-content: center; margin: 0 auto 0.5rem; font-size: 1.5rem; font-weight: bold;">
            ${userEmail ? userEmail[0].toUpperCase() : 'U'}
          </div>
          <div style="font-weight: 600;">${userRole}</div>
          <div style="font-size: 0.8rem; color: var(--text-secondary);">${userEmail}</div>
        </div>
        
        <div class="sidebar-item active">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7"></rect><rect x="14" y="3" width="7" height="7"></rect><rect x="14" y="14" width="7" height="7"></rect><rect x="3" y="14" width="7" height="7"></rect></svg>
          Overview
        </div>
        <div class="sidebar-item">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg>
          Students
        </div>
        <div class="sidebar-item">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"></path><polyline points="3.27 6.96 12 12.01 20.73 6.96"></polyline><line x1="12" y1="22.08" x2="12" y2="12"></line></svg>
          Companies
        </div>
        <div class="sidebar-item">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>
          Offers
        </div>
      </aside>
      <main class="main-content">
        <div class="flex justify-between items-center mb-4">
          <h2>Dashboard Overview</h2>
          <button id="logout-btn" class="btn btn-outline">Logout</button>
        </div>
        
        <div class="stats-grid">
          <div class="card stat-card">
            <span class="stat-label">Total Students</span>
            <span class="stat-value" id="stat-students">...</span>
          </div>
          <div class="card stat-card">
            <span class="stat-label">Placed Students</span>
            <span class="stat-value" id="stat-placed">...</span>
          </div>
          <div class="card stat-card">
            <span class="stat-label">Active Companies</span>
            <span class="stat-value" id="stat-companies">...</span>
          </div>
          <div class="card stat-card">
            <span class="stat-label">Offers Generated</span>
            <span class="stat-value" id="stat-offers">...</span>
          </div>
        </div>

        <div class="card">
          <h3 class="mb-4">Recent Activity</h3>
          <p style="color: var(--text-secondary);">No recent activity found.</p>
        </div>
      </main>
    `;

    container.querySelector('#logout-btn').addEventListener('click', () => {
      this.app.logout();
    });

    return container;
  }
}

window.DashboardView = DashboardView;
