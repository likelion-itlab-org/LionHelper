import axios from 'axios';

/**
 * Django 백엔드 통신을 위한 공통 Axios 인스턴스
 */
const api = axios.create({
  // 환경변수가 없을 경우 로컬 호스트(8000)를 기본값으로 사용
  baseURL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000',

  // [중요] 세션 쿠키(sessionid, csrftoken)를 백엔드와 주고받기 위한 필수 설정
  withCredentials: true,

  headers: {
    'Content-Type': 'application/json',
  },
});

/**
 * 요청 인터셉터: Django의 CSRF 보호를 위해 쿠키에서 csrftoken을 읽어 헤더에 삽입
 */
api.interceptors.request.use(
  (config) => {
    // 서버 사이드 렌더링(SSR) 중에는 document가 없으므로 체크
    if (typeof document !== 'undefined') {
      const csrfToken = document.cookie
        .split('; ')
        .find((row) => row.startsWith('csrftoken='))
        ?.split('=')[1];

      if (csrfToken) {
        // Django는 기본적으로 'X-CSRFToken' 헤더를 확인합니다.
        config.headers['X-CSRFToken'] = csrfToken;
      }
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

/**
 * 응답 인터셉터: 공통 에러 처리 (예: 401 권한 없음 시 로그아웃 처리 등)
 */
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // 여기에 로그인 페이지로 리다이렉트하는 등의 공통 로직을 추가할 수 있습니다.
      console.error('인증이 만료되었습니다. 다시 로그인해주세요.');
    }
    return Promise.reject(error);
  }
);

export default api;
