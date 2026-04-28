import logging
from typing import List, Tuple, Optional, Dict
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import pinecone
from config import settings

logger = logging.getLogger(__name__)

class RAGSystem:
    def __init__(self):
        """Initialize RAG system with embeddings and Pinecone"""
        self.is_ready = False
        try:
            if not settings.openai_api_key or not settings.pinecone_api_key:
                logger.warning("⚠️  API keys not configured. RAG System in limited mode.")
                return
            
            logger.info("🚀 Initializing RAG System...")
            
            # Initialize OpenAI embeddings with dimension 512 (matches Pinecone index)
            self.embeddings = OpenAIEmbeddings(
                model=settings.embedding_model,
                api_key=settings.openai_api_key,
                dimensions=512  # Match Pinecone index dimension
            )
            logger.info("✓ OpenAI embeddings initialized")
            
            # Initialize Pinecone with new API
            self.pc = pinecone.Pinecone(api_key=settings.pinecone_api_key)
            self.index = self.pc.Index(settings.pinecone_index_name)
            logger.info(f"✓ Pinecone connected (index: {settings.pinecone_index_name})")
            
            # Initialize LLM
            self.llm = ChatOpenAI(
                model=settings.openai_model,
                api_key=settings.openai_api_key,
                temperature=0.7
            )
            logger.info(f"✓ LLM initialized ({settings.openai_model})")
            
            self.is_ready = True
            logger.info("✓✓✓ RAG System ready!")
            
        except Exception as e:
            logger.error(f"❌ Error initializing RAG System: {str(e)}")
            self.is_ready = False
        
    def _format_docs(self, docs):
        """Format retrieved documents for the prompt"""
    
    def _format_docs(self, docs: List[dict]) -> str:
        """Format documents for LLM context"""
        if not docs:
            return "Tidak ada dokumen relevan."
        return "\n\n".join(
            f"Source {i+1}:\n{doc.get('text', '')}" 
            for i, doc in enumerate(docs)
        )
    
    def query(self, question: str, top_k: int = 5) -> Tuple[str, List[dict]]:
        """Query the RAG system using Pinecone and OpenAI"""
        try:
            if not self.is_ready:
                return "❌ RAG System belum siap. Periksa API keys di .env", []
            
            logger.info(f"🔍 Processing query: {question[:50]}...")
            
            # Get embeddings for the question
            question_embedding = self.embeddings.embed_query(question)
            
            # Search Pinecone
            search_results = self.index.query(
                vector=question_embedding,
                top_k=top_k,
                include_metadata=True
            )
            
            if not search_results.get('matches'):
                logger.warning("No relevant documents found")
                return "Tidak ada dokumen yang relevan ditemukan di database.", []
            
            # Format retrieved documents
            docs = []
            sources = []
            for i, match in enumerate(search_results['matches']):
                doc_text = match.get('metadata', {}).get('text', '')
                docs.append({'text': doc_text})
                sources.append({
                    "document_id": i,
                    "filename": match.get('metadata', {}).get('filename', 'Unknown'),
                    "page": match.get('metadata', {}).get('page', 1),
                    "score": match.get('score', 0.0),
                    "text_sample": doc_text[:200]
                })
            
            # Create RAG prompt
            template = """Gunakan konteks berikut untuk menjawab pertanyaan dengan detail.
Jika jawaban tidak ada di konteks, katakan "Informasi tidak tersedia".

KONTEKS:
{context}

PERTANYAAN: {question}

JAWAB dalam Bahasa Indonesia, detail, dan jelas."""

            prompt = ChatPromptTemplate.from_template(template)
            
            # Generate answer
            chain = prompt | self.llm
            response = chain.invoke({
                "context": self._format_docs(docs),
                "question": question
            })
            
            answer = response.content if hasattr(response, 'content') else str(response)
            
            logger.info(f"✓ Query completed. Sources: {len(sources)}")
            return answer, sources
            
        except Exception as e:
            error_msg = f"❌ Error in RAG query: {str(e)}"
            logger.error(error_msg)
            return error_msg, []
    
    def add_documents(self, documents: List[str], metadatas: List[dict]) -> bool:
        """Add documents to Pinecone vector store"""
        try:
            if not self.is_ready:
                logger.error("❌ RAG System not ready")
                return False
            
            logger.info(f"📤 Adding {len(documents)} documents to Pinecone...")
            
            # Generate embeddings and upsert to Pinecone
            vectors_to_upsert = []
            for i, (doc, metadata) in enumerate(zip(documents, metadatas)):
                embedding = self.embeddings.embed_query(doc)
                vector_id = metadata.get('id', f"doc_{i}")
                vectors_to_upsert.append({
                    "id": vector_id,
                    "values": embedding,
                    "metadata": {**metadata, "text": doc}
                })
            
            # Upsert vectors to Pinecone
            if vectors_to_upsert:
                self.index.upsert(vectors=vectors_to_upsert)
            
            logger.info(f"✓ Successfully added {len(documents)} documents")
            return True
            
        except Exception as e:
            logger.error(f"❌ Error adding documents: {str(e)}")
            return False
    
    def delete_document(self, document_id: str) -> bool:
        """Delete a document from Pinecone"""
        try:
            if not self.is_ready:
                return False
            
            logger.info(f"🗑️  Deleting document: {document_id}")
            self.index.delete(ids=[document_id])
            return True
            
        except Exception as e:
            logger.error(f"❌ Error deleting document: {str(e)}")
            return False
    
    def health_check(self) -> dict:
        """Check RAG system health"""
        return {
            "status": "ready" if self.is_ready else "not_ready",
            "has_openai_key": bool(settings.openai_api_key),
            "has_pinecone_key": bool(settings.pinecone_api_key),
            "vector_db": settings.vector_db_type,
            "embedding_model": settings.embedding_model,
            "llm_model": settings.openai_model
        }
