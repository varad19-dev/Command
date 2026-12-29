
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from database import (
    create_table,
    add_mission,
    get_missions,
    get_mission_by_id,
    update_mission,
    delete_mission 
)

app = FastAPI(title="COMMAND API")

create_table()


class Mission(BaseModel):
    title: str
    deadline: str
    priority: str


@app.get("/")
def home():
    return {
        "message": "COMMAND API is operational",
        "status": "active",
        "version": "0.1",
        "system": "COMMAND Mission Control"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }



@app.post("/missions")
def create_mission(mission: Mission):

    add_mission(
        mission.title,
        mission.deadline,
        mission.priority
    )

    return {
        "message": f"Mission '{mission.title}' created successfully.",
        "mission": mission
    }



@app.get("/missions")
def list_missions():

    missions = get_missions()

    return {
        "missions": missions,
        "total_missions": len(missions)
    }



@app.get("/missions/{mission_id}")
def get_single_mission(mission_id: int):

    mission = get_mission_by_id(mission_id)

    if mission is None:
        raise HTTPException(
            status_code=404,
            detail="Mission not found"
        )

    return {
        "mission": mission
    }



@app.put("/missions/{mission_id}")
def update_existing_mission(mission_id: int, mission: Mission):

    existing_mission = get_mission_by_id(mission_id)

    if existing_mission is None:
        raise HTTPException(
            status_code=404,
            detail="Mission not found"
        )

    update_mission(
        mission_id,
        mission.title,
        mission.deadline,
        mission.priority
    )

    return {
        "message": f"Mission '{mission.title}' updated successfully.",
        "mission": mission
    }

@app.delete("/missions/{mission_id}")
def delete_existing_mission(mission_id: int):

    existing_mission = get_mission_by_id(mission_id)

    if existing_mission is None:
        raise HTTPException(
            status_code=404,
            detail="Mission not found"
        )

    delete_mission(mission_id)

    return {
        "message": f"Mission with ID '{mission_id}' deleted successfully."
    }