import api from './api';

export const attendanceService = {
  postAttendance: (data: unknown) => api.post('/api/v1/attendance', data),
  getMyAttendance: () => api.get('/api/v1/attendance/me'),
  updateAttendance: (id: number, data: unknown) => api.patch(`/api/v1/attendance/${id}`, data),
};