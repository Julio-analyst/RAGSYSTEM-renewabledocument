import React, { useState } from 'react';
import { apiClient } from '../services/apiClient';

interface DocumentUploaderProps {
  onUploadSuccess: () => void;
}

export const DocumentUploader: React.FC<DocumentUploaderProps> = ({ onUploadSuccess }) => {
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [isDragging, setIsDragging] = useState(false);

  const handleFileUpload = async (file: File) => {
    setIsLoading(true);
    setError(null);

    try {
      await apiClient.uploadDocument(file);
      onUploadSuccess();
      alert(`Dokumen "${file.name}" berhasil diunggah!`);
    } catch (err: any) {
      const errorMessage = err.response?.data?.detail || 'Gagal mengunggah dokumen';
      setError(errorMessage);
    } finally {
      setIsLoading(false);
    }
  };

  const handleDrop = (e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    setIsDragging(false);
    const files = e.dataTransfer.files;
    if (files.length > 0) {
      handleFileUpload(files[0]);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (files && files.length > 0) {
      handleFileUpload(files[0]);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6 mb-6">
      <h2 className="text-2xl font-bold mb-4">Unggah Dokumen</h2>
      
      <div
        onDragOver={() => setIsDragging(true)}
        onDragLeave={() => setIsDragging(false)}
        onDrop={handleDrop}
        className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition ${
          isDragging ? 'border-blue-500 bg-blue-50' : 'border-gray-300'
        }`}
      >
        <input
          type="file"
          id="file-input"
          onChange={handleChange}
          disabled={isLoading}
          accept=".pdf,.docx,.txt,.doc"
          className="hidden"
        />
        <label htmlFor="file-input" className="cursor-pointer block">
          <div className="text-4xl mb-2">📁</div>
          <p className="text-gray-700 font-semibold">
            Seret dan lepas dokumen di sini
          </p>
          <p className="text-gray-500 text-sm">atau klik untuk memilih</p>
          <p className="text-gray-500 text-xs mt-2">Format: PDF, DOCX, TXT</p>
        </label>
      </div>

      {isLoading && (
        <div className="mt-4 text-center">
          <div className="inline-block animate-spin">⏳</div>
          <p className="text-gray-600">Mengunggah dokumen...</p>
        </div>
      )}

      {error && (
        <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded text-red-700">
          {error}
        </div>
      )}
    </div>
  );
};
