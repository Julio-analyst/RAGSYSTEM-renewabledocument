import React, { useState } from 'react';
import { apiClient } from '../services/apiClient';
import { QueryResponse } from '../types';

interface QueryInterfaceProps {
  onQuerySubmit: (result: QueryResponse) => void;
}

export const QueryInterface: React.FC<QueryInterfaceProps> = ({ onQuerySubmit }) => {
  const [query, setQuery] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!query.trim()) {
      setError('Silakan masukkan pertanyaan');
      return;
    }

    setIsLoading(true);
    setError(null);

    try {
      const result = await apiClient.searchQuery({
        query,
        top_k: 5,
        threshold: 0.7,
      });
      onQuerySubmit(result);
      setQuery('');
    } catch (err: any) {
      const errorMessage = err.response?.data?.detail || 'Gagal memproses pertanyaan';
      setError(errorMessage);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6 mb-6">
      <h2 className="text-2xl font-bold mb-4">Tanyakan Sesuatu</h2>
      
      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label htmlFor="query" className="block text-sm font-medium text-gray-700 mb-2">
            Pertanyaan Anda
          </label>
          <textarea
            id="query"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            disabled={isLoading}
            placeholder="Tanyakan tentang kebijakan, prosedur, atau informasi lainnya..."
            className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none"
            rows={4}
          />
        </div>

        <button
          type="submit"
          disabled={isLoading}
          className="w-full bg-blue-500 hover:bg-blue-600 disabled:bg-gray-400 text-white font-bold py-2 px-4 rounded-lg transition"
        >
          {isLoading ? '⏳ Mencari...' : '🔍 Cari'}
        </button>
      </form>

      {error && (
        <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded text-red-700">
          {error}
        </div>
      )}
    </div>
  );
};
