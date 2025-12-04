// Processing status display component

import React from 'react';
import { TaskStatusResponse, ProcessingStatus } from '../types/api';

interface ProcessingStatusProps {
  taskId: string;
  status: TaskStatusResponse;
  onReset: () => void;
}

const ProcessingStatusComponent: React.FC<ProcessingStatusProps> = ({ taskId, status, onReset }) => {
  const getStatusColor = (status: ProcessingStatus): string => {
    switch (status) {
      case ProcessingStatus.PENDING:
        return 'text-yellow-600 bg-yellow-100';
      case ProcessingStatus.PROCESSING:
        return 'text-blue-600 bg-blue-100';
      case ProcessingStatus.COMPLETED:
        return 'text-green-600 bg-green-100';
      case ProcessingStatus.FAILED:
        return 'text-red-600 bg-red-100';
      case ProcessingStatus.CANCELLED:
        return 'text-gray-600 bg-gray-100';
      default:
        return 'text-gray-600 bg-gray-100';
    }
  };

  const getStatusIcon = (status: ProcessingStatus): string => {
    switch (status) {
      case ProcessingStatus.PENDING:
        return '⏳';
      case ProcessingStatus.PROCESSING:
        return '🔄';
      case ProcessingStatus.COMPLETED:
        return '✅';
      case ProcessingStatus.FAILED:
        return '❌';
      case ProcessingStatus.CANCELLED:
        return '⏹️';
      default:
        return '❓';
    }
  };

  const formatDate = (dateString?: string): string => {
    if (!dateString) return '';
    return new Date(dateString).toLocaleString();
  };

  const getProgressBarColor = (status: ProcessingStatus): string => {
    switch (status) {
      case ProcessingStatus.PROCESSING:
        return 'bg-blue-500';
      case ProcessingStatus.COMPLETED:
        return 'bg-green-500';
      case ProcessingStatus.FAILED:
      case ProcessingStatus.CANCELLED:
        return 'bg-red-500';
      default:
        return 'bg-gray-300';
    }
  };

  return (
    <div className="max-w-2xl mx-auto p-6 bg-white rounded-lg shadow-md">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">
          Processing Status
        </h2>
        <p className="text-gray-600">
          Task ID: <span className="font-mono text-sm">{taskId}</span>
        </p>
      </div>

      {/* Status Badge */}
      <div className="mb-6">
        <div className={`inline-flex items-center px-3 py-2 rounded-full text-sm font-medium ${getStatusColor(status.status)}`}>
          <span className="mr-2 text-lg">{getStatusIcon(status.status)}</span>
          {status.status.charAt(0).toUpperCase() + status.status.slice(1)}
        </div>
      </div>

      {/* Progress Bar */}
      <div className="mb-6">
        <div className="flex justify-between items-center mb-2">
          <span className="text-sm font-medium text-gray-700">Progress</span>
          <span className="text-sm text-gray-500">{status.progress}%</span>
        </div>
        <div className="w-full bg-gray-200 rounded-full h-2">
          <div
            className={`h-2 rounded-full transition-all duration-300 ${getProgressBarColor(status.status)}`}
            style={{ width: `${status.progress}%` }}
          ></div>
        </div>
      </div>

      {/* Status Message */}
      <div className="mb-6">
        <h3 className="text-sm font-medium text-gray-700 mb-1">Current Step:</h3>
        <p className="text-gray-600">{status.message}</p>
      </div>

      {/* Timing Information */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
        <div>
          <h4 className="text-sm font-medium text-gray-700 mb-1">Started:</h4>
          <p className="text-sm text-gray-600">
            {status.created_at ? formatDate(status.created_at) : 'Not started'}
          </p>
        </div>
        <div>
          <h4 className="text-sm font-medium text-gray-700 mb-1">Processing:</h4>
          <p className="text-sm text-gray-600">
            {status.started_at ? formatDate(status.started_at) : 'Not started'}
          </p>
        </div>
        <div>
          <h4 className="text-sm font-medium text-gray-700 mb-1">Completed:</h4>
          <p className="text-sm text-gray-600">
            {status.completed_at ? formatDate(status.completed_at) : 'In progress'}
          </p>
        </div>
      </div>

      {/* Error Information */}
      {status.status === ProcessingStatus.FAILED && status.error_message && (
        <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-md">
          <h3 className="text-sm font-medium text-red-800 mb-2">Error Details:</h3>
          <p className="text-sm text-red-700">{status.error_message}</p>
        </div>
      )}

      {/* Statistics */}
      {status.result?.statistics && (
        <div className="mb-6">
          <h3 className="text-sm font-medium text-gray-700 mb-3">Analysis Results:</h3>
          <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
            <div className="text-center p-3 bg-gray-50 rounded-lg">
              <div className="text-2xl font-bold text-gray-900">
                {status.result.statistics.commits_analyzed}
              </div>
              <div className="text-xs text-gray-600">Commits</div>
            </div>
            <div className="text-center p-3 bg-gray-50 rounded-lg">
              <div className="text-2xl font-bold text-gray-900">
                {status.result.statistics.api_changes_found}
              </div>
              <div className="text-xs text-gray-600">API Changes</div>
            </div>
            <div className="text-center p-3 bg-gray-50 rounded-lg">
              <div className="text-2xl font-bold text-gray-900">
                {status.result.statistics.dependency_updates_found}
              </div>
              <div className="text-xs text-gray-600">Dependencies</div>
            </div>
            <div className="text-center p-3 bg-gray-50 rounded-lg">
              <div className="text-2xl font-bold text-gray-900">
                {status.result.statistics.schema_changes_found}
              </div>
              <div className="text-xs text-gray-600">Schema Changes</div>
            </div>
            <div className="text-center p-3 bg-gray-50 rounded-lg">
              <div className="text-2xl font-bold text-gray-900">
                {status.result.statistics.breaking_changes_count}
              </div>
              <div className="text-xs text-gray-600">Breaking</div>
            </div>
          </div>
        </div>
      )}

      {/* Action Buttons */}
      <div className="flex space-x-4">
        {status.status === ProcessingStatus.COMPLETED && status.result && (
          <button
            onClick={() => {
              const element = document.createElement('a');
              const file = new Blob([status.result!.release_notes], { type: 'text/markdown' });
              element.href = URL.createObjectURL(file);
              element.download = `release-notes-${taskId}.md`;
              document.body.appendChild(element);
              element.click();
              document.body.removeChild(element);
            }}
            className="bg-green-600 text-white px-4 py-2 rounded-md hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-green-500 focus:ring-offset-2 transition-colors"
          >
            📥 Download Notes
          </button>
        )}

        {(status.status === ProcessingStatus.COMPLETED || status.status === ProcessingStatus.FAILED) && (
          <button
            onClick={onReset}
            className="bg-gray-600 text-white px-4 py-2 rounded-md hover:bg-gray-700 focus:outline-none focus:ring-2 focus:ring-gray-500 focus:ring-offset-2 transition-colors"
          >
            🔄 New Analysis
          </button>
        )}
      </div>
    </div>
  );
};

export default ProcessingStatusComponent;
