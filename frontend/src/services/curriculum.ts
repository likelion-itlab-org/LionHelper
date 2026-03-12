import api from './api';

export const curriculumService = {
  // 과정
  getCourses: () => api.get('/api/v1/courses'),
  getCourse: (id: number) => api.get(`/api/v1/courses/${id}`),
  postCourse: (data: unknown) => api.post('/api/v1/courses', data),
  updateCourse: (id: number, data: unknown) => api.put(`/api/v1/courses/${id}`, data),
  deleteCourse: (id: number) => api.delete(`/api/v1/courses/${id}`),

  // 이슈 (기존 /issues → /trainees/issues)
  getIssues: () => api.get('/api/v1/trainees/issues'),
  postIssue: (data: unknown) => api.post('/api/v1/trainees/issues', data),
  updateIssue: (id: number, data: unknown) => api.patch(`/api/v1/trainees/issues/${id}`, data),
};