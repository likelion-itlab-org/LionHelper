import api from './api';

export interface NoticeData {
  title: string;
  content: string;
}

export const noticeService = {
  getNotices: () => api.get('/api/v1/notices'),
  getNotice: (id: number) => api.get(`/api/v1/notices/${id}`),
  postNotice: (data: NoticeData) => api.post('/api/v1/notices', data),
  updateNotice: (id: number, data: NoticeData) => api.put(`/api/v1/notices/${id}`, data),
  deleteNotice: (id: number) => api.delete(`/api/v1/notices/${id}`),
  markRead: (id: number) => api.post(`/api/v1/notices/${id}/read`),
  getStats: (id: number) => api.get(`/api/v1/notices/${id}/stats`),
};