from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db, engine
from models import Base
from schemas import DocumentCreate, DocumentResponse
import crud

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/documents", response_model=List[DocumentResponse])
def get_all_documents(db: Session = Depends(get_db)):
    documents = crud.get_all_documents(db)
    return [DocumentResponse.model_validate(doc) for doc in documents]


@app.post(
    "/documents", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED
)
def create_document(document: DocumentCreate, db: Session = Depends(get_db)):
    try:
        new_document = crud.create_document(db, document)
        return DocumentResponse.model_validate(new_document)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi khi tạo tài liệu: {str(e)}",
        )


@app.delete("/documents/{document_id}", status_code=status.HTTP_200_OK)
def delete_document(document_id: int, db: Session = Depends(get_db)):
    document = crud.get_document_by_id(db, document_id)

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy tài liệu với ID {document_id}",
        )

    crud.delete_document(db, document)

    return {"message": f"Đã xóa tài liệu ID {document_id} thành công"}
