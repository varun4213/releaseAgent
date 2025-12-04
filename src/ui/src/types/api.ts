// TypeScript type definitions for the GitSage Web UI API

export interface ProcessRepoRequest {
  repo_url: string;
  commit_count: number;
  model_id?: string;
  output_format: string;
}

export interface ProcessRepoResponse {
  task_id: string;
  status: ProcessingStatus;
  message: string;
  repo_url: string;
  created_at: string;
}

export enum ProcessingStatus {
  PENDING = 'pending',
  PROCESSING = 'processing',
  COMPLETED = 'completed',
  FAILED = 'failed',
  CANCELLED = 'cancelled'
}

export interface TaskStatusResponse {
  task_id: string;
  status: ProcessingStatus;
  progress: number;
  message: string;
  created_at: string;
  started_at?: string;
  completed_at?: string;
  error_message?: string;
  result?: {
    release_notes: string;
    metadata: {
      commit_count: number;
      model_used: string;
      generated_at: string;
      task_id: string;
      repo_path: string;
      output_dir: string;
    };
    statistics: {
      commits_analyzed: number;
      api_changes_found: number;
      dependency_updates_found: number;
      schema_changes_found: number;
      breaking_changes_count: number;
    };
    errors: any[];
    warnings: any[];
    file_path: string;
    download_url: string;
  };
}

export interface AvailableModel {
  id: string;
  name: string;
  provider: string;
  size: string;
  description: string;
}

export interface AvailableModelsResponse {
  models: AvailableModel[];
}

export interface ApiError {
  error: string;
  message: string;
  detail?: string;
}
