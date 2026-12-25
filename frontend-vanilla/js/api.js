const API_URL = 'http://localhost:8000/api/v1';

class ApiService {
  constructor() {
    this.token = localStorage.getItem('access_token');
  }

  setToken(token) {
    this.token = token;
    localStorage.setItem('access_token', token);
  }

  clearToken() {
    this.token = null;
    localStorage.removeItem('access_token');
  }

  async request(endpoint, options = {}) {
    const headers = {
      'Content-Type': 'application/json',
      ...options.headers,
    };

    if (this.token) {
      headers['Authorization'] = `Bearer ${this.token}`;
    }

    try {
      const response = await fetch(`${API_URL}${endpoint}`, {
        ...options,
        headers,
      });

      if (!response.ok) {
        if (response.status === 401) {
          this.clearToken();
          window.app.navigate('login');
        }
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || 'API Request Failed');
      }

      return await response.json();
    } catch (error) {
      console.error(`API Error (${endpoint}):`, error);
      throw error;
    }
  }

  // Auth endpoints
  async login(email, password) {
    // FastAPI OAuth2PasswordRequestForm expects form data
    const formData = new URLSearchParams();
    formData.append('username', email);
    formData.append('password', password);

    try {
      const response = await fetch(`${API_URL}/auth/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded'
        },
        body: formData
      });
      
      if (!response.ok) {
          const errorData = await response.json().catch(() => ({}));
          throw new Error(errorData.detail || 'Login Failed');
      }
      const data = await response.json();
      this.setToken(data.access_token);
      return data;
    } catch (error) {
      // Demo fallback if backend is not running
      if (email === 'student@university.edu' || email === 'officer@placement.com' || email === 'admin@placement.com' || email === 'hr@google.com') {
        console.warn("Backend not reachable. Using DEMO mode.");
        this.setToken('demo_token');
        return { access_token: 'demo_token', token_type: 'bearer' };
      }
      throw error;
    }
  }

  async getMe() {
    if (this.token === 'demo_token') {
      return { email: 'student@university.edu', role: 'Student' };
    }
    return this.request('/users/me');
  }

  // Dashboard / General Endpoints
  async getDashboardStats() {
    // Mocking for now if endpoint doesn't exist, replace with real API call
    try {
      return await this.request('/dashboard/stats');
    } catch(e) {
      return {
        totalStudents: 1250,
        placedStudents: 850,
        activeCompanies: 45,
        offersGenerated: 1100
      }
    }
  }
}

window.api = new ApiService();
