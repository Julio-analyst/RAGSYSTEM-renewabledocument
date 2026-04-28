import axios, { AxiosInstance } from 'axios';
import { Document, QueryRequest, QueryResponse } from '../types';

class APIClient {
  private client: AxiosInstance;

  constructor(baseURL: string = 'http://localhost:8000/api') {
    this.client = axios.create({
      baseURL,
      headers: {
        'Content-Type': 'application/json',
      },
    });
  }

  // Document endpoints
  async uploadDocument(file: File): Promise<Document> {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await this.client.post('/documents/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  }

  async getDocuments(): Promise<Document[]> {
    const response = await this.client.get('/documents');
    return response.data;
  }

  async deleteDocument(documentId: number): Promise<{ message: string }> {
    const response = await this.client.delete(`/documents/${documentId}`);
    return response.data;
  }

  // Query endpoints
  async searchQuery(request: QueryRequest): Promise<QueryResponse> {
    const response = await this.client.post('/query/search', request);
    return response.data;
  }

  async getQueryHistory(skip: number = 0, limit: number = 10): Promise<QueryResponse[]> {
    const response = await this.client.get('/query/history', {
      params: { skip, limit },
    });
    return response.data;
  }

  // Health check
  async healthCheck(): Promise<{ status: string }> {
    const response = await this.client.get('/health', {
      baseURL: 'http://localhost:8000',
    });
    return response.data;
  }
}

export const apiClient = new APIClient();
