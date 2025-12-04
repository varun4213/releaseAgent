// Repository input form component

import React, { useState, useEffect } from 'react';
import { ProcessRepoRequest, AvailableModel } from '../types/api';
import ApiService from '../services/api';

interface RepoInputFormProps {
  onSubmit: (request: ProcessRepoRequest) => void;
  isLoading: boolean;
}

const RepoInputForm: React.FC<RepoInputFormProps> = ({ onSubmit, isLoading }) => {
  const [formData, setFormData] = useState<ProcessRepoRequest>({
    repo_url: '',
    commit_count: 20,
    model_id: '',
    output_format: 'markdown'
  });

  const [availableModels, setAvailableModels] = useState<AvailableModel[]>([]);
  const [isLoadingModels, setIsLoadingModels] = useState(true);
  const [errors, setErrors] = useState<{ [key: string]: string }>({});

  // Load available models on component mount
  useEffect(() => {
    const loadModels = async () => {
      try {
        const response = await ApiService.getAvailableModels();
        setAvailableModels(response.models);

        // Set default model
        if (response.models.length > 0) {
          setFormData(prev => ({
            ...prev,
            model_id: response.models[1]?.id || response.models[0]?.id || ''
          }));
        }
      } catch (error) {
        console.error('Failed to load models:', error);
      } finally {
        setIsLoadingModels(false);
      }
    };

    loadModels();
  }, []);

  const validateForm = (): boolean => {
    const newErrors: { [key: string]: string } = {};

    // Validate repository URL
    if (!formData.repo_url.trim()) {
      newErrors.repo_url = 'Repository URL is required';
    } else if (!isValidGithubUrl(formData.repo_url)) {
      newErrors.repo_url = 'Please enter a valid GitHub repository URL';
    }

    // Validate commit count
    if (formData.commit_count < 1 || formData.commit_count > 100) {
      newErrors.commit_count = 'Commit count must be between 1 and 100';
    }

    // Validate model selection
    if (!formData.model_id) {
      newErrors.model_id = 'Please select a model';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const isValidGithubUrl = (url: string): boolean => {
    const githubUrlPattern = /^https:\/\/github\.com\/[\w-]+\/[\w.-]+\/?$/;
    return githubUrlPattern.test(url);
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    if (validateForm()) {
      onSubmit(formData);
    }
  };

  const handleInputChange = (field: keyof ProcessRepoRequest) => (
    e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>
  ) => {
    const value = field === 'commit_count' ? parseInt(e.target.value) || 20 : e.target.value;
    setFormData(prev => ({
      ...prev,
      [field]: value
    }));

    // Clear error when user starts typing
    if (errors[field]) {
      setErrors(prev => ({
        ...prev,
        [field]: ''
      }));
    }
  };

  return (
    <div className="max-w-2xl mx-auto p-6 bg-white rounded-lg shadow-md">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">
          Generate Release Notes
        </h2>
        <p className="text-gray-600">
          Enter a GitHub repository URL to automatically generate release notes from recent commits.
        </p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-6">
        {/* Repository URL */}
        <div>
          <label htmlFor="repo_url" className="block text-sm font-medium text-gray-700 mb-2">
            GitHub Repository URL *
          </label>
          <input
            type="url"
            id="repo_url"
            value={formData.repo_url}
            onChange={handleInputChange('repo_url')}
            placeholder="https://github.com/owner/repository"
            className={`w-full px-3 py-2 border rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 ${
              errors.repo_url ? 'border-red-500' : 'border-gray-300'
            }`}
            disabled={isLoading}
          />
          {errors.repo_url && (
            <p className="mt-1 text-sm text-red-600">{errors.repo_url}</p>
          )}
        </div>

        {/* Commit Count */}
        <div>
          <label htmlFor="commit_count" className="block text-sm font-medium text-gray-700 mb-2">
            Number of Commits to Analyze
          </label>
          <input
            type="number"
            id="commit_count"
            value={formData.commit_count}
            onChange={handleInputChange('commit_count')}
            min="1"
            max="100"
            className={`w-full px-3 py-2 border rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 ${
              errors.commit_count ? 'border-red-500' : 'border-gray-300'
            }`}
            disabled={isLoading}
          />
          {errors.commit_count && (
            <p className="mt-1 text-sm text-red-600">{errors.commit_count}</p>
          )}
          <p className="mt-1 text-sm text-gray-500">
            How many recent commits to analyze (1-100, default: 20)
          </p>
        </div>

        {/* Model Selection */}
        <div>
          <label htmlFor="model_id" className="block text-sm font-medium text-gray-700 mb-2">
            AI Model *
          </label>
          {isLoadingModels ? (
            <div className="flex items-center space-x-2">
              <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-blue-600"></div>
              <span className="text-sm text-gray-500">Loading models...</span>
            </div>
          ) : (
            <select
              id="model_id"
              value={formData.model_id}
              onChange={handleInputChange('model_id')}
              className={`w-full px-3 py-2 border rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 ${
                errors.model_id ? 'border-red-500' : 'border-gray-300'
              }`}
              disabled={isLoading}
            >
              {availableModels.map((model) => (
                <option key={model.id} value={model.id}>
                  {model.name} - {model.description}
                </option>
              ))}
            </select>
          )}
          {errors.model_id && (
            <p className="mt-1 text-sm text-red-600">{errors.model_id}</p>
          )}
        </div>

        {/* Submit Button */}
        <div>
          <button
            type="submit"
            disabled={isLoading || isLoadingModels}
            className="w-full bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors"
          >
            {isLoading ? (
              <div className="flex items-center justify-center space-x-2">
                <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
                <span>Processing...</span>
              </div>
            ) : (
              'Generate Release Notes'
            )}
          </button>
        </div>
      </form>

      {/* Tips */}
      <div className="mt-6 p-4 bg-blue-50 rounded-md">
        <h3 className="text-sm font-medium text-blue-900 mb-2">Tips:</h3>
        <ul className="text-sm text-blue-700 space-y-1">
          <li>• Repository must be publicly accessible</li>
          <li>• Larger repositories may take longer to process</li>
          <li>• Smaller models are faster, larger models provide better quality</li>
          <li>• Maximum repository size: 200MB</li>
        </ul>
      </div>
    </div>
  );
};

export default RepoInputForm;
