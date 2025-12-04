// Release notes display component

import React, { useState } from 'react';
import { TaskStatusResponse } from '../types/api';

interface ReleaseNotesDisplayProps {
  taskId: string;
  status: TaskStatusResponse;
  onReset: () => void;
}

const ReleaseNotesDisplay: React.FC<ReleaseNotesDisplayProps> = ({ taskId, status, onReset }) => {
  const [activeTab, setActiveTab] = useState<'preview' | 'raw'>('preview');

  if (!status.result) {
    return null;
  }

  const { release_notes, metadata, statistics } = status.result;

  const handleCopyToClipboard = async () => {
    try {
      await navigator.clipboard.writeText(release_notes);
      // You could add a toast notification here
      alert('Release notes copied to clipboard!');
    } catch (err) {
      console.error('Failed to copy to clipboard:', err);
    }
  };

  const handleDownload = () => {
    const element = document.createElement('a');
    const file = new Blob([release_notes], { type: 'text/markdown' });
    element.href = URL.createObjectURL(file);
    element.download = `release-notes-${taskId}.md`;
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
  };

  const formatMarkdown = (markdown: string): string => {
    // Basic markdown formatting - in a real app, you'd use a proper markdown renderer
    return markdown
      .replace(/^# (.*$)/gm, '<h1 class="text-3xl font-bold text-gray-900 mb-4">$1</h1>')
      .replace(/^## (.*$)/gm, '<h2 class="text-2xl font-semibold text-gray-800 mt-6 mb-3">$1</h2>')
      .replace(/^### (.*$)/gm, '<h3 class="text-xl font-medium text-gray-700 mt-4 mb-2">$1</h3>')
      .replace(/^\- (.*$)/gm, '<li class="ml-4">$1</li>')
      .replace(/^\*\*([^*]+)\*\*/gm, '<strong class="font-semibold">$1</strong>')
      .replace(/\n\n/g, '</p><p class="mb-4">')
      .replace(/^(?!<[h|l|d|p])/gm, '<p class="mb-4">')
      .replace(/(?![h|l|d|p]>)$/gm, '</p>');
  };

  return (
    <div className="max-w-4xl mx-auto p-6 bg-white rounded-lg shadow-md">
      {/* Header */}
      <div className="mb-6">
        <div className="flex justify-between items-start mb-4">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">
              Generated Release Notes
            </h1>
            <p className="text-gray-600">
              Task ID: <span className="font-mono text-sm">{taskId}</span>
            </p>
          </div>
          <button
            onClick={onReset}
            className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 transition-colors"
          >
            🔄 New Analysis
          </button>
        </div>

        {/* Metadata */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6 p-4 bg-gray-50 rounded-lg">
          <div>
            <h3 className="text-sm font-medium text-gray-700">Model Used</h3>
            <p className="text-sm text-gray-600 font-mono">{metadata.model_used.split('/').pop()}</p>
          </div>
          <div>
            <h3 className="text-sm font-medium text-gray-700">Commits Analyzed</h3>
            <p className="text-sm text-gray-600">{statistics.commits_analyzed}</p>
          </div>
          <div>
            <h3 className="text-sm font-medium text-gray-700">Generated</h3>
            <p className="text-sm text-gray-600">
              {new Date(metadata.generated_at).toLocaleDateString()}
            </p>
          </div>
          <div>
            <h3 className="text-sm font-medium text-gray-700">Breaking Changes</h3>
            <p className={`text-sm font-medium ${statistics.breaking_changes_count > 0 ? 'text-red-600' : 'text-green-600'}`}>
              {statistics.breaking_changes_count}
            </p>
          </div>
        </div>

        {/* Action Buttons */}
        <div className="flex space-x-4 mb-6">
          <button
            onClick={handleDownload}
            className="bg-green-600 text-white px-4 py-2 rounded-md hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-green-500 focus:ring-offset-2 transition-colors"
          >
            📥 Download Markdown
          </button>
          <button
            onClick={handleCopyToClipboard}
            className="bg-gray-600 text-white px-4 py-2 rounded-md hover:bg-gray-700 focus:outline-none focus:ring-2 focus:ring-gray-500 focus:ring-offset-2 transition-colors"
          >
            📋 Copy to Clipboard
          </button>
        </div>

        {/* Statistics */}
        {statistics && (
          <div className="mb-6">
            <h3 className="text-lg font-medium text-gray-900 mb-3">Analysis Summary</h3>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              <div className="text-center p-4 bg-blue-50 rounded-lg">
                <div className="text-3xl font-bold text-blue-600">{statistics.commits_analyzed}</div>
                <div className="text-sm text-blue-800">Commits Analyzed</div>
              </div>
              <div className="text-center p-4 bg-purple-50 rounded-lg">
                <div className="text-3xl font-bold text-purple-600">{statistics.api_changes_found}</div>
                <div className="text-sm text-purple-800">API Changes</div>
              </div>
              <div className="text-center p-4 bg-orange-50 rounded-lg">
                <div className="text-3xl font-bold text-orange-600">{statistics.dependency_updates_found}</div>
                <div className="text-sm text-orange-800">Dependencies</div>
              </div>
              <div className="text-center p-4 bg-red-50 rounded-lg">
                <div className="text-3xl font-bold text-red-600">{statistics.breaking_changes_count}</div>
                <div className="text-sm text-red-800">Breaking Changes</div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Tab Navigation */}
      <div className="border-b border-gray-200 mb-6">
        <nav className="-mb-px flex space-x-8">
          <button
            onClick={() => setActiveTab('preview')}
            className={`py-2 px-1 border-b-2 font-medium text-sm ${
              activeTab === 'preview'
                ? 'border-blue-500 text-blue-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
            }`}
          >
            👁️ Preview
          </button>
          <button
            onClick={() => setActiveTab('raw')}
            className={`py-2 px-1 border-b-2 font-medium text-sm ${
              activeTab === 'raw'
                ? 'border-blue-500 text-blue-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
            }`}
          >
            📝 Raw Markdown
          </button>
        </nav>
      </div>

      {/* Content */}
      <div className="min-h-[400px]">
        {activeTab === 'preview' ? (
          <div
            className="prose prose-blue max-w-none"
            dangerouslySetInnerHTML={{ __html: formatMarkdown(release_notes) }}
          />
        ) : (
          <div className="bg-gray-50 p-4 rounded-lg">
            <pre className="text-sm text-gray-800 whitespace-pre-wrap overflow-x-auto">
              <code>{release_notes}</code>
            </pre>
          </div>
        )}
      </div>

      {/* Warnings/Errors */}
      {(status.result.errors?.length > 0 || status.result.warnings?.length > 0) && (
        <div className="mt-6">
          {status.result.errors?.length > 0 && (
            <div className="mb-4 p-4 bg-red-50 border border-red-200 rounded-lg">
              <h3 className="text-sm font-medium text-red-800 mb-2">Errors:</h3>
              <ul className="text-sm text-red-700 space-y-1">
                {status.result.errors.map((error, index) => (
                  <li key={index}>• {typeof error === 'string' ? error : error.error || JSON.stringify(error)}</li>
                ))}
              </ul>
            </div>
          )}

          {status.result.warnings?.length > 0 && (
            <div className="p-4 bg-yellow-50 border border-yellow-200 rounded-lg">
              <h3 className="text-sm font-medium text-yellow-800 mb-2">Warnings:</h3>
              <ul className="text-sm text-yellow-700 space-y-1">
                {status.result.warnings.map((warning, index) => (
                  <li key={index}>• {typeof warning === 'string' ? warning : JSON.stringify(warning)}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default ReleaseNotesDisplay;
