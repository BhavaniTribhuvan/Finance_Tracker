/**
 * src/api/axios.js
 * =================
 * Purpose: Create a configured Axios instance for all API calls.
 *
 * Why not use plain fetch()?
 *   Axios is more powerful:
 *   - Auto-parses JSON responses
 *   - Auto-stringifies request bodies
 *   - Interceptors (middleware for requests/responses)
 *   - Better error handling
 *
 * What is an interceptor?
 *   Think of it as middleware for HTTP requests.
 *   Request interceptor: runs BEFORE every request is sent
 *   Response interceptor: runs AFTER every response is received
 *
 * Our strategy:
 *   1. Create an Axios instance with the Django base URL
 *   2. Add a request interceptor that reads the token from
 *      localStorage and adds it to the Authorization header
 *   3. Add a response interceptor that catches 401 errors
 *      and tries to refresh the token automatically
 *
 * Interview Question:
 *   Q: "Why store JWT in localStorage vs cookies?"
 *   A: localStorage: simpler, accessible by JS, vulnerable to XSS
 *      httpOnly cookies: not accessible by JS, safe from XSS, but needs CSRF protection
 *      For learning projects: localStorage is fine.
 *      For production: prefer httpOnly cookies.
 */

import axios from 'axios';

// ---- Create Axios Instance ----
// baseURL: prepended to all request URLs automatically
// So axiosInstance.get('/transactions/') → GET http://localhost:8000/api/transactions/
const axiosInstance = axios.create({
  baseURL: 'http://localhost:8000/api/', // Django backend URL
  timeout: 10000,                        // 10 second timeout
  headers: {
    'Content-Type': 'application/json', // All requests send JSON
  },
});

// ---- Request Interceptor ----
// This function runs BEFORE every request is sent.
// It reads the access token from localStorage and adds it to the header.
axiosInstance.interceptors.request.use(
  (config) => {
    // Read the access token from localStorage
    // (stored there during login)
    const token = localStorage.getItem('access_token');

    if (token) {
      // Add the JWT to the Authorization header
      // Django expects: "Authorization: Bearer <token>"
      config.headers['Authorization'] = `Bearer ${token}`;
    }

    // Must return config — this is the modified request config
    return config;
  },
  (error) => {
    // If there's an error building the request, reject it
    return Promise.reject(error);
  }
);

// ---- Response Interceptor ----
// This function runs AFTER every response is received.
// It handles 401 Unauthorized errors by refreshing the token.
axiosInstance.interceptors.response.use(
  // Success case: just return the response as-is
  (response) => response,

  // Error case: check if it's a 401 (token expired)
  async (error) => {
    // originalRequest holds the failed request config
    const originalRequest = error.config;

    // Check: is this a 401 error AND have we not already retried?
    // _retry flag prevents infinite loops (don't retry the retry!)
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true; // Mark as retried

      try {
        // Try to get a new access token using the refresh token
        const refreshToken = localStorage.getItem('refresh_token');

        const response = await axios.post(
          'http://localhost:8000/api/token/refresh/',
          { refresh: refreshToken }
        );

        // Store the new access token
        const newAccessToken = response.data.access;
        localStorage.setItem('access_token', newAccessToken);

        // Update the failed request's header with the new token
        originalRequest.headers['Authorization'] = `Bearer ${newAccessToken}`;

        // Retry the original request with the new token
        return axiosInstance(originalRequest);

      } catch (refreshError) {
        // Refresh token is also expired — force logout
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        // Redirect to login page
        window.location.href = '/login';
        return Promise.reject(refreshError);
      }
    }

    // For other errors (400, 404, 500...), just reject normally
    return Promise.reject(error);
  }
);

export default axiosInstance;
