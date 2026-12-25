class App {
  constructor() {
    this.root = document.getElementById('root');
    this.routes = {
      'login': LoginView,
      'dashboard': DashboardView,
    };
    this.currentUser = null;
    this.init();
  }

  async init() {
    window.addEventListener('hashchange', () => this.handleRoute());
    await this.checkAuth();
    this.handleRoute();
  }

  async checkAuth() {
    if (window.api.token) {
      try {
        this.currentUser = await window.api.getMe();
      } catch (e) {
        this.currentUser = null;
        window.api.clearToken();
      }
    }
  }

  navigate(route) {
    window.location.hash = route;
  }

  handleRoute() {
    let hash = window.location.hash.slice(1) || 'dashboard';
    
    // Auth Guard
    if (!this.currentUser && hash !== 'login') {
      this.navigate('login');
      return;
    }
    if (this.currentUser && hash === 'login') {
      this.navigate('dashboard');
      return;
    }

    const ViewClass = this.routes[hash] || this.routes['dashboard'];
    const view = new ViewClass(this);
    this.root.innerHTML = '';
    this.root.appendChild(view.render());
    
    if(view.onMount) {
        view.onMount();
    }
  }

  logout() {
    window.api.clearToken();
    this.currentUser = null;
    this.navigate('login');
  }
}

document.addEventListener('DOMContentLoaded', () => {
  window.app = new App();
});
