from sqlalchemy.orm import Session
from . import models, schemas
from .auth import get_password_hash
from fastapi import HTTPException

# Users
def create_user(db: Session, user: schemas.UserCreate):
    hashed = get_password_hash(user.password)
    db_user = models.User(username=user.username, hashed_password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

# Issues
def create_issue(db: Session, issue: schemas.IssueCreate, owner_id: int):
    db_issue = models.Issue(**issue.dict(), owner_id=owner_id)
    db.add(db_issue)
    db.commit()
    db.refresh(db_issue)
    return db_issue

def get_issues(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Issue).offset(skip).limit(limit).all()

def get_issue(db: Session, issue_id: int):
    return db.query(models.Issue).filter(models.Issue.id == issue_id).first()

def update_issue(db: Session, issue_id: int, patch: dict):
    issue = db.query(models.Issue).filter(models.Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    for key, value in patch.items():
        if hasattr(issue, key) and value is not None:
            setattr(issue, key, value)
    db.commit()
    db.refresh(issue)
    return issue

def delete_issue(db: Session, issue_id: int):
    issue = db.query(models.Issue).filter(models.Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    db.delete(issue)
    db.commit()
    return True
