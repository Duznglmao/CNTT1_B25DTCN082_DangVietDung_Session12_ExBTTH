from sqlalchemy.orm import Session

from models import DocumentModel
from schemas import DocumentCreate


def get_all_documents(db: Session):
    return db.query(DocumentModel).all()


def get_document_by_id(db: Session, document_id: int):
    return db.query(DocumentModel).filter(DocumentModel.id == document_id).first()


def create_document(db: Session, document: DocumentCreate):
    db_document = DocumentModel(
        title=document.title,
        subject=document.subject,
        document_type=document.document_type,
        file_url=document.file_url,
    )

    try:
        db.add(db_document)
        db.commit()
        db.refresh(db_document)
        return db_document
    except Exception as e:
        db.rollback()
        raise e


def delete_document(db: Session, document: DocumentModel):
    try:
        db.delete(document)
        db.commit()
    except Exception as e:
        db.rollback()
        raise e
