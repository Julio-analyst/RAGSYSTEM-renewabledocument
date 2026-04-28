export interface Document {
  id: number;
  filename: string;
  document_type: string;
  created_at: string;
  updated_at: string;
  total_chunks: number;
}

export interface QueryRequest {
  query: string;
  top_k?: number;
  threshold?: number;
}

export interface SourceReference {
  document_id: number;
  filename: string;
  page: number;
  chunk_index: number;
  score: number;
  text_sample: string;
}

export interface QueryResponse {
  query: string;
  answer: string;
  sources: SourceReference[];
  confidence: number;
  timestamp: string;
}

export interface ApiError {
  detail: string;
  status_code: number;
}
