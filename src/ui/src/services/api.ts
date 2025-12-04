// API service for GitSage Web UI

import axios from 'axios';
import {
  ProcessRepoRequest,
  ProcessRepoResponse,
  TaskStatusResponse,
  AvailableModelsResponse,
  ProcessingStatus
} from '../types/api';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000, // 30 seconds timeout
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    console.log(`Making ${config.method?.toUpperCase()} request to ${config.url}`);
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    console.error('API Error:', error.response?.data || error.message);
    return Promise.reject(error);
  }
);

export class ApiService {
  /** Start processing a repository */
  static async processRepository(request: ProcessRepoRequest): Promise<ProcessRepoResponse> {
    const response = await api.post<ProcessRepoResponse>('/process-repo', request);
    return response.data;
  }

  /** Get task status */
  static async getTaskStatus(taskId: string): Promise<TaskStatusResponse> {
    const response = await api.get<TaskStatusResponse>(`/status/${taskId}`);
    return response.data;
  }

  /** Download release notes */
  static async downloadReleaseNotes(taskId: string): Promise<string> {
    const response = await api.get(`/download/${taskId}`, {
      responseType: 'text',
    });
    return response.data;
  }

  /** Get available models */
  static async getAvailableModels(): Promise<AvailableModelsResponse> {
    const response = await api.get<AvailableModelsResponse>('/models');
    return response.data;
  }

  /** Health check */
  static async healthCheck(): Promise<any> {
    const response = await api.get('/health');
    return response.data;
  }

  /** Poll task status until completion */
  static async pollTaskStatus(
    taskId: string,
    onProgress?: (status: TaskStatusResponse) => void,
    pollInterval: number = 2000
  ): Promise<TaskStatusResponse> {
    return new Promise((resolve, reject) => {
      const poll = async () => {
        try {
          const status = await this.getTaskStatus(taskId);

          if (onProgress) {
            onProgress(status);
          }

          if (status.status === ProcessingStatus.COMPLETED) {
            resolve(status);
          } else if (status.status === ProcessingStatus.FAILED) {
            reject(new Error(status.error_message || 'Task failed'));
          } else if (status.status === ProcessingStatus.CANCELLED) {
            reject(new Error('Task was cancelled'));
          } else {
            // Continue polling
            setTimeout(poll, pollInterval);
          }
        } catch (error) {
          reject(error);
        }
      };

      poll();
    });
  }
}

export default ApiService;
