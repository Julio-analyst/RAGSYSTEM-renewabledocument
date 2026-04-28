import React from 'react';
import { QueryResponse } from '../types';

interface QueryResultProps {
  result: QueryResponse;
}

// Function to format answer text with bullet points and numbered lists
const formatAnswer = (text: string): JSX.Element => {
  // Split by newlines
  const lines = text.split('\n').filter(line => line.trim());
  const elements: JSX.Element[] = [];
  let listItems: string[] = [];
  let listType: 'number' | 'bullet' | null = null;

  lines.forEach((line, idx) => {
    const trimmed = line.trim();
    
    // Check for numbered items (1., 2., etc. or **1.** format)
    const numberMatch = trimmed.match(/^(\*{0,2}\d+\.\*{0,2}|\d+\.)\s+/);
    if (numberMatch) {
      if (listType === 'bullet' && listItems.length > 0) {
        // Flush bullet list
        elements.push(
          <ul key={`bullet-${idx}`} className="list-disc list-inside ml-2 mb-3 space-y-1">
            {listItems.map((item, i) => (
              <li key={i} className="text-gray-800">{item.replace(/^[-•]\s+/, '')}</li>
            ))}
          </ul>
        );
        listItems = [];
      }
      listType = 'number';
      listItems.push(trimmed.replace(numberMatch[0], ''));
    } 
    // Check for bullet points (-, •, *)
    else if (trimmed.match(/^[-•*]\s+/)) {
      if (listType === 'number' && listItems.length > 0) {
        // Flush number list
        elements.push(
          <ol key={`number-${idx}`} className="list-decimal list-inside ml-2 mb-3 space-y-1">
            {listItems.map((item, i) => (
              <li key={i} className="text-gray-800">{item}</li>
            ))}
          </ol>
        );
        listItems = [];
      }
      listType = 'bullet';
      listItems.push(trimmed);
    } 
    else {
      // Regular paragraph
      if (listItems.length > 0) {
        if (listType === 'number') {
          elements.push(
            <ol key={`number-${idx}`} className="list-decimal list-inside ml-2 mb-3 space-y-1">
              {listItems.map((item, i) => (
                <li key={i} className="text-gray-800">{item}</li>
              ))}
            </ol>
          );
        } else if (listType === 'bullet') {
          elements.push(
            <ul key={`bullet-${idx}`} className="list-disc list-inside ml-2 mb-3 space-y-1">
              {listItems.map((item, i) => (
                <li key={i} className="text-gray-800">{item.replace(/^[-•*]\s+/, '')}</li>
              ))}
            </ul>
          );
        }
        listItems = [];
        listType = null;
      }
      
      if (trimmed) {
        elements.push(
          <p key={`p-${idx}`} className="text-gray-800 mb-3 leading-relaxed">
            {trimmed}
          </p>
        );
      }
    }
  });

  // Flush remaining list
  if (listItems.length > 0) {
    if (listType === 'number') {
      elements.push(
        <ol key="number-end" className="list-decimal list-inside ml-2 mb-3 space-y-1">
          {listItems.map((item, i) => (
            <li key={i} className="text-gray-800">{item}</li>
          ))}
        </ol>
      );
    } else if (listType === 'bullet') {
      elements.push(
        <ul key="bullet-end" className="list-disc list-inside ml-2 mb-3 space-y-1">
          {listItems.map((item, i) => (
            <li key={i} className="text-gray-800">{item.replace(/^[-•*]\s+/, '')}</li>
          ))}
        </ul>
      );
    }
  }

  return <>{elements}</>;
};

export const QueryResult: React.FC<QueryResultProps> = ({ result }) => {
  const confidencePercentage = Math.round(result.confidence * 100);
  const confidenceColor =
    confidencePercentage >= 80 ? 'text-green-600' :
    confidencePercentage >= 60 ? 'text-yellow-600' :
    'text-red-600';

  return (
    <div className="bg-white rounded-lg shadow-md p-6 mb-6">
      <div className="mb-6">
        <h3 className="text-lg font-semibold text-gray-700 mb-2">Pertanyaan</h3>
        <p className="text-gray-600 italic">"{result.query}"</p>
      </div>

      <div className="mb-6">
        <div className="flex items-center justify-between mb-2">
          <h3 className="text-lg font-semibold text-gray-700">Jawaban</h3>
          <span className={`font-bold ${confidenceColor}`}>
            Kepercayaan: {confidencePercentage}%
          </span>
        </div>
        <div className="bg-blue-50 p-4 rounded-lg border-l-4 border-blue-500">
          {formatAnswer(result.answer)}
        </div>
      </div>

      {result.sources.length > 0 && (
        <div>
          <h3 className="text-lg font-semibold text-gray-700 mb-3">Sumber Referensi</h3>
          <div className="space-y-3">
            {result.sources.map((source, index) => (
              <div key={index} className="bg-gray-50 p-4 rounded border-l-4 border-gray-300">
                <div className="flex justify-between items-start mb-2">
                  <div>
                    <p className="font-semibold text-gray-700">
                      {index + 1}. {source.filename}
                    </p>
                    <p className="text-sm text-gray-500">
                      Halaman {source.page} • Bagian {source.chunk_index + 1}
                    </p>
                  </div>
                  <span className="inline-block bg-blue-100 text-blue-800 text-xs font-semibold px-3 py-1 rounded">
                    {(source.score * 100).toFixed(1)}%
                  </span>
                </div>
                <p className="text-gray-700 text-sm italic">
                  "{source.text_sample.substring(0, 150)}..."
                </p>
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="mt-4 text-xs text-gray-500">
        Hasil pada: {new Date(result.timestamp).toLocaleString('id-ID')}
      </div>
    </div>
  );
};
