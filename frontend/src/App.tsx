import React, { useState } from 'react';
import { DocumentUploader, QueryInterface, QueryResult } from './components';
import { QueryResponse } from './types';
import './App.css';

function App() {
  const [queryResults, setQueryResults] = useState<QueryResponse[]>([]);
  const [refreshTrigger, setRefreshTrigger] = useState(0);

  const handleQuerySubmit = (result: QueryResponse) => {
    setQueryResults([result, ...queryResults]);
  };

  const handleUploadSuccess = () => {
    setRefreshTrigger(prev => prev + 1);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="max-w-4xl mx-auto px-4 py-8">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-800 mb-2">🤖 RAG System</h1>
          <p className="text-gray-600">
            Retrieval-Augmented Generation untuk pencarian dokumen cerdas
          </p>
        </div>

        {/* Main Content */}
        <div className="space-y-6">
          {/* Document Uploader */}
          <DocumentUploader onUploadSuccess={handleUploadSuccess} />

          {/* Query Interface */}
          <QueryInterface onQuerySubmit={handleQuerySubmit} />

          {/* Query Results */}
          <div className="space-y-4">
            {queryResults.length === 0 ? (
              <div className="bg-white rounded-lg shadow-md p-8 text-center">
                <p className="text-gray-500 text-lg">
                  Tanyakan sesuatu untuk melihat hasil di sini...
                </p>
              </div>
            ) : (
              queryResults.map((result, index) => (
                <QueryResult key={index} result={result} />
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
