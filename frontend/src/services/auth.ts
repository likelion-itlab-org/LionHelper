import api from './api';

export interface LoginData {
  username: string;
  password: string;
}

export interface PasswordChangeData {
  old_password: string;
  new_password: string;
}

export const authService = {
  postLogin: (data: LoginData) => api.post('/api/v1/auth/login', data),
  postLogout: () => api.post('/api/v1/auth/logout'),
  getMe: () => api.post('/api/v1/auth/me'),
  changePassword: (data: PasswordChangeData) => api.post('/api/v1/auth/password', data),
};