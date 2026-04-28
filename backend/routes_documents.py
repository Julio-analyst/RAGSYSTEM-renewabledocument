from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, status
from sqlalchemy.orm import Session
import logging
from typing import List
from datetime import datetime
import hashlib
import os
import tempfile

from models import Document, DocumentChunk
from schemas import DocumentResponse
from document_processor import DocumentProcessor
from rag_system import RAGSystem
from database import get_db

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/documents", tags=["documents"])

rag_system = RAGSystem()

@router.post("/upload", response_model=DocumentResponse)
async def upload_document(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """Upload and process a document"""
    try:
        logger.info(f"📤 Uploading document: {file.filename}")
        
        # Read file content
        content = await file.read()
        file_hash = hashlib.md5(content).hexdigest()
        
        # Save to temporary location
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            tmp.write(content)
            temp_path = tmp.name
        
        try:
            # Process document
            text, chunks, doc_format = DocumentProcessor.process_document(temp_path, file.filename)
            
            if not chunks:
                raise HTTPException(status_code=400, detail="Failed to process document")
            
            # Check if document already exists by content hash
            existing_doc = db.query(Document).filter(Document.content_hash == file_hash).first()
            if existing_doc:
                logger.info(f"📦 Document already exists: {existing_doc.filename}, deleting old version...")
                # Delete old document and its chunks
                db.query(DocumentChunk).filter(DocumentChunk.document_id == existing_doc.id).delete()
                db.delete(existing_doc)
                db.commit()
            
            # Save document to database
            document = Document(
                filename=file.filename,
                document_type=doc_format,
                content_hash=file_hash,
                total_chunks=len(chunks)
            )
            db.add(document)
            db.flush()  # Get the document ID
            
            # Create chunks and prepare for vector store
            metadatas = []
            chunk_texts = []
            
            for i, chunk in enumerate(chunks):
                doc_chunk = DocumentChunk(
                    document_id=document.id,
                    chunk_index=i,
                    content=chunk
                )
                db.add(doc_chunk)
                
                chunk_texts.append(chunk)
                metadatas.append({
                    "document_id": str(document.id),
                    "filename": file.filename,
                    "chunk_index": i,
                    "page": (i // 5) + 1,
                    "doc_type": doc_format
                })
            
            db.commit()
            
            # Add to Pinecone vector store
            if rag_system.is_ready and chunk_texts:
                success = rag_system.add_documents(chunk_texts, metadatas)
                if success:
                    logger.info(f"✓ Document added to vector store with {len(chunks)} chunks")
                else:
                    logger.warning("⚠️  Document saved to DB but failed to add to vector store")
            
            logger.info(f"✓ Document uploaded successfully: {file.filename}")
            
            return DocumentResponse(
                id=document.id,
                filename=document.filename,
                document_type=document.document_type,
                created_at=document.created_at,
                updated_at=document.updated_at,
                total_chunks=len(chunks)
            )
        
        finally:
            # Clean up temp file
            if os.path.exists(temp_path):
                os.remove(temp_path)
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Error uploading document: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error uploading document: {str(e)}")

@router.get("/")
async def list_documents(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """List all documents"""
    try:
        documents = db.query(Document).offset(skip).limit(limit).all()
        logger.info(f"📋 Retrieved {len(documents)} documents")
        return documents
    except Exception as e:
        logger.error(f"❌ Error listing documents: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{document_id}")
async def delete_document(document_id: int, db: Session = Depends(get_db)):
    """Delete a document"""
    try:
        document = db.query(Document).filter(Document.id == document_id).first()
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        db.delete(document)
        db.commit()
        
        logger.info(f"✓ Document deleted: {document_id}")
        
        return {"message": f"Document {document_id} deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Error deleting document: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
        db.flush()
        
        # Create chunks and add to vector store
        metadatas = []
        for i, chunk in enumerate(chunks):
            doc_chunk = DocumentChunk(
                document_id=document.id,
                chunk_index=i,
                content=chunk
            )
            db.add(doc_chunk)
            metadatas.append({
                "document_id": document.id,
                "filename": file.filename,
                "chunk_index": i,
                "page": i // 5 + 1  # Estimate page number
            })
        
        # Add to vector store
        rag_system.add_documents(chunks, metadatas)
        
        db.commit()
        
        # Clean up temp file
        os.remove(temp_path)
        
        logger.info(f"Document uploaded: {file.filename} with {len(chunks)} chunks")
        
        return DocumentResponse(
            id=document.id,
            filename=document.filename,
            document_type=document.document_type,
            created_at=document.created_at,
            updated_at=document.updated_at,
            total_chunks=len(chunks)
        )
    
    except Exception as e:
        logger.error(f"Error uploading document: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/", response_model=List[DocumentResponse])
async def list_documents(db: Session = Depends(get_db)):
    """List all documents"""
    try:
        documents = db.query(Document).all()
        return documents
    except Exception as e:
        logger.error(f"Error listing documents: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{document_id}")
async def delete_document(document_id: int, db: Session = Depends(get_db)):
    """Delete a document"""
    try:
        document = db.query(Document).filter(Document.id == document_id).first()
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        db.delete(document)
        db.commit()
        
        logger.info(f"Document deleted: {document_id}")
        
        return {"message": "Document deleted successfully"}
    except Exception as e:
        logger.error(f"Error deleting document: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
