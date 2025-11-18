from fastapi import FastAPI, Depends, HTTPException
from . import models, schemas, crud
from .database import engine, Base, get_db
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from .auth import authenticate_user, create_access_token, get_current_active_user
from .websocket import router as ws_router, manager

Base.metadata.create_all(bind=engine)

app = FastAPI(title="IssueTracker")
app.include_router(ws_router)

@app.post("/auth/register", response_model=schemas.UserOut)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = crud.get_user_by_username(db, user.username)
    if existing:
        raise HTTPException(status_code=400, detail="Username already registered")
    return crud.create_user(db, user)

@app.post("/auth/token")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    token = create_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}

@app.get('/users/me', response_model=schemas.UserOut)
def read_users_me(current_user: models.User = Depends(get_current_active_user)):
    return current_user

@app.post('/issues', response_model=schemas.IssueOut)
def create_issue(issue: schemas.IssueCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_active_user)):
    created = crud.create_issue(db, issue, owner_id=current_user.id)
    # push notification
    try:
        import asyncio
        asyncio.create_task(manager.broadcast(f'New issue: {created.title}'))
    except Exception:
        pass
    return created

@app.get('/issues')
def list_issues(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_issues(db, skip=skip, limit=limit)

@app.get('/issues/{issue_id}', response_model=schemas.IssueOut)
def get_issue(issue_id: int, db: Session = Depends(get_db)):
    issue = crud.get_issue(db, issue_id)
    if not issue:
        raise HTTPException(status_code=404, detail='Not found')
    return issue

@app.patch('/issues/{issue_id}', response_model=schemas.IssueOut)
def patch_issue(issue_id: int, patch: schemas.IssueUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_active_user)):
    updated = crud.update_issue(db, issue_id, patch.dict())
    return updated

@app.delete('/issues/{issue_id}')
def remove_issue(issue_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_active_user)):
    crud.delete_issue(db, issue_id)
    return {"message": "deleted"}
