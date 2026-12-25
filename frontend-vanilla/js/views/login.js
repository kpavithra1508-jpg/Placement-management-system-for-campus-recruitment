class LoginView {
  constructor(app) {
    this.app = app;
  }

  render() {
    const container = document.createElement('div');
    container.className = 'auth-wrapper animate-fade-in';
    
    container.innerHTML = `
      <div class="auth-card">
        <div class="auth-header">
          <h1 class="auth-title">Welcome Back</h1>
          <p class="auth-subtitle">Sign in to Apex Placement AI</p>
        </div>
        <form id="login-form">
          <div class="form-group">
            <label class="form-label" for="email">Email</label>
            <input class="form-input" type="email" id="email" required placeholder="name@university.edu" value="student@university.edu">
          </div>
          <div class="form-group mb-4">
            <label class="form-label" for="password">Password</label>
            <input class="form-input" type="password" id="password" required placeholder="Enter password from .env">
          </div>
          <div id="login-error" class="form-group hidden" style="color: var(--danger); font-size: 0.85rem; text-align: center;"></div>
          <button type="submit" class="btn btn-primary" style="width: 100%; font-size: 1rem; padding: 0.75rem; margin-bottom: 0.5rem;">Sign In</button>
          <button type="button" id="demo-btn" class="btn btn-outline" style="width: 100%; font-size: 1rem; padding: 0.75rem;">Quick Demo Access</button>
        </form>
        <div class="mt-4 text-center" style="font-size: 0.85rem; color: var(--text-secondary);">
          Other Demo Accounts:<br>
          officer@placement.com | hr@google.com | admin@placement.com
        </div>
      </div>
    `;

    const form = container.querySelector('#login-form');
    const demoBtn = container.querySelector('#demo-btn');
    const errorDiv = container.querySelector('#login-error');
    
    demoBtn.addEventListener('click', async (e) => {
      e.preventDefault();
      const emailInput = form.querySelector('#email');
      const passwordInput = form.querySelector('#password');
      emailInput.value = 'student@university.edu';
      if (!passwordInput.value) {
        errorDiv.textContent = 'Enter the DEMO_STUDENT_PASSWORD configured in your .env file.';
        errorDiv.classList.remove('hidden');
        passwordInput.focus();
        return;
      }
      try {
        demoBtn.textContent = 'Entering Demo...';
        errorDiv.classList.add('hidden');
        await window.api.login(emailInput.value, passwordInput.value);
        await this.app.checkAuth();
        this.app.navigate('dashboard');
      } catch (err) {
        errorDiv.textContent = err.message || 'Invalid credentials';
        errorDiv.classList.remove('hidden');
      } finally {
        demoBtn.textContent = 'Quick Demo Access';
      }
    });

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const email = form.querySelector('#email').value;
      const password = form.querySelector('#password').value;
      const submitBtn = form.querySelector('button[type="submit"]');
      
      try {
        submitBtn.textContent = 'Signing in...';
        submitBtn.disabled = true;
        errorDiv.classList.add('hidden');
        
        await window.api.login(email, password);
        await this.app.checkAuth();
        this.app.navigate('dashboard');
      } catch (err) {
        errorDiv.textContent = err.message || 'Invalid credentials';
        errorDiv.classList.remove('hidden');
      } finally {
        submitBtn.textContent = 'Sign In';
        submitBtn.disabled = false;
      }
    });

    return container;
  }
}

window.LoginView = LoginView;
