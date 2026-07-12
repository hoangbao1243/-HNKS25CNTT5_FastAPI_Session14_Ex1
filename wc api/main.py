from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, get_db
import models
import crud
from schemas import TeamCreate, TeamResponse

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "World Cup API is running"}


@app.get("/teams", response_model=list[TeamResponse])
def get_teams(db: Session = Depends(get_db)):
    return crud.get_all(db)


@app.get("/teams/{team_id}", response_model=TeamResponse)
def get_team(team_id: int, db: Session = Depends(get_db)):
    team = crud.get_one(db, team_id)

    if not team:
        raise HTTPException(status_code=404, detail="Team not found")

    return team


@app.post("/teams", response_model=TeamResponse)
def add_team(team: TeamCreate, db: Session = Depends(get_db)):
    return crud.create(db, team)


@app.put("/teams/{team_id}", response_model=TeamResponse)
def update_team(team_id: int, team: TeamCreate, db: Session = Depends(get_db)):
    data = crud.update(db, team_id, team)

    if not data:
        raise HTTPException(status_code=404, detail="Team not found")

    return data


@app.delete("/teams/{team_id}")
def delete_team(team_id: int, db: Session = Depends(get_db)):
    data = crud.delete(db, team_id)

    if not data:
        raise HTTPException(status_code=404, detail="Team not found")

    return {"message": "Delete success"}


@app.get("/teams/search", response_model=list[TeamResponse])
def search_team(group_name: str, db: Session = Depends(get_db)):
    return crud.search(db, group_name)


@app.get("/teams/sort", response_model=list[TeamResponse])
def sort_team(order: str = "desc", db: Session = Depends(get_db)):
    return crud.sort(db, order)