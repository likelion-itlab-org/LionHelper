import api from './api';

export const checklistService = {
  getChecklists: () => api.get('/api/v1/checklists'),
  submitChecklist: (data: unknown) => api.post('/api/v1/checklists/submit', data),

  // 미체크 사유
  getUncheckedReasons: () => api.get('/api/v1/unchecked/reasons'),
  postUncheckedReason: (data: unknown) => api.post('/api/v1/unchecked/reasons', data),
  updateUncheckedReason: (id: number, data: unknown) =>
    api.patch(`/api/v1/unchecked/reasons/${id}`, data),

  // 통계
  getStatsOverall: () => api.get('/api/v1/stats/overall'),
  getStatsManagers: () => api.get('/api/v1/stats/managers'),
};