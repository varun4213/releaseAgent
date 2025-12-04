// Main App component for GitSage Web UI

import React, { useState, useEffect } from 'react';
import RepoInputForm from './components/RepoInputForm';
import ProcessingStatus from './components/ProcessingStatus';
import ReleaseNotesDisplay from './components/ReleaseNotesDisplay';
import { ProcessRepoRequest, TaskStatusResponse, ProcessingStatus as TaskStatus } from './types/api';
import ApiService from './services/api';

import './App.css';

type AppState = 'input' | 'processing' | 'completed';

function App() {
  const [appState, setAppState] = useState<AppState>('input');
  const [taskId, setTaskId] = useState<string>('');
  const [taskStatus, setTaskStatus] = useState<TaskStatusResponse | null>(null);
  const [error, setError] = useState<string>('');

  // Cleanup on unmount
  useEffect(() => {
    return () => {
      // Any cleanup needed when component unmounts
    };
  }, []);

  const handleFormSubmit = async (request: ProcessRepoRequest) => {
    try {
      setError('');
      setAppState('processing');

      // Start processing
      const response = await ApiService.processRepository(request);
      setTaskId(response.task_id);

      // Start polling for status updates
      ApiService.pollTaskStatus(
        response.task_id,
        (status) => {
          setTaskStatus(status);

          if (status.status === TaskStatus.COMPLETED) {
            setAppState('completed');
          } else if (status.status === TaskStatus.FAILED) {
            setError(status.error_message || 'Processing failed');
            setAppState('input');
          }
        }
      ).catch((err) => {
        console.error('Polling error:', err);
        setError(err.message || 'Failed to process repository');
        setAppState('input');
      });

    } catch (err: any) {
      console.error('Form submission error:', err);
      setError(err.response?.data?.detail || err.message || 'Failed to start processing');
      setAppState('input');
    }
  };

  const handleReset = () => {
    setAppState('input');
    setTaskId('');
    setTaskStatus(null);
    setError('');
  };

  const handleBackToInput = () => {
    setAppState('input');
  };

  return (
    <div className="min-h-screen bg-gray-100">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="text-3xl">🔍</div>
              <div>
                <h1 className="text-2xl font-bold text-gray-900">GitSage</h1>
                <p className="text-sm text-gray-600">AI-Powered Release Notes Generator</p>
              </div>
            </div>
            {appState !== 'input' && (
              <button
                onClick={handleReset}
                className="bg-gray-600 text-white px-4 py-2 rounded-md hover:bg-gray-700 focus:outline-none focus:ring-2 focus:ring-gray-500 focus:ring-offset-2 transition-colors"
              >
                🔄 New Analysis
              </button>
            )}
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Error Display */}
        {error && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-md">
            <div className="flex">
              <div className="ml-3">
                <h3 className="text-sm font-medium text-red-800">Error</h3>
                <div className="mt-2 text-sm text-red-700">
                  <p>{error}</p>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Content based on state */}
        {appState === 'input' && (
          <div>
            <div className="text-center mb-8">
              <h2 className="text-4xl font-bold text-gray-900 mb-4">
                Generate Release Notes from GitHub Repositories
              </h2>
              <p className="text-xl text-gray-600 max-w-3xl mx-auto">
                Transform your Git commit history into professional release notes using advanced AI.
                Simply provide a GitHub repository URL and let GitSage do the rest.
              </p>
            </div>
            <RepoInputForm onSubmit={handleFormSubmit} isLoading={false} />
          </div>
        )}

        {appState === 'processing' && taskStatus && (
          <ProcessingStatus
            taskId={taskId}
            status={taskStatus}
            onReset={handleReset}
          />
        )}

        {appState === 'completed' && taskStatus && (
          <ReleaseNotesDisplay
            taskId={taskId}
            status={taskStatus}
            onReset={handleReset}
          />
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="text-center text-gray-600">
            <p className="mb-2">
              Powered by <span className="font-semibold">GitSage</span> and AWS Bedrock AI
            </p>
            <p className="text-sm">
              Generate comprehensive release notes from your Git commit history
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;
