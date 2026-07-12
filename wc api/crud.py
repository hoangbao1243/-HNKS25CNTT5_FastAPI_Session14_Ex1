from sqlalchemy import asc, desc
from models import Team


def get_all(db):
    return db.query(Team).all()


def get_one(db, team_id):
    return db.query(Team).filter(Team.id == team_id).first()


def create(db, team):
    new_team = Team(**team.model_dump())
    db.add(new_team)
    db.commit()
    db.refresh(new_team)
    return new_team


def update(db, team_id, team):
    data = db.query(Team).filter(Team.id == team_id).first()

    if not data:
        return None

    data.country_name = team.country_name
    data.coach_name = team.coach_name
    data.group_name = team.group_name
    data.points = team.points

    db.commit()
    db.refresh(data)

    return data


def delete(db, team_id):
    data = db.query(Team).filter(Team.id == team_id).first()

    if not data:
        return None

    db.delete(data)
    db.commit()

    return True


def search(db, keyword):
    return db.query(Team).filter(
        Team.group_name.like(f"%{keyword}%")
    ).all()


def sort(db, order):
    if order == "asc":
        return db.query(Team).order_by(asc(Team.points)).all()

    return db.query(Team).order_by(desc(Team.points)).all()