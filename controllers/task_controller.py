from fastapi import APIRouter, Depends, status                   
from sqlalchemy.orm import Session                                 

from config.database import get_db                                 
from models.user_model import User                                  
from schemas.task_schema import TaskCreate, TaskUpdate, TaskResponse  
from services.task_service import TaskService                       
from utils.dependencies import get_current_user                  

router = APIRouter(prefix="/tasks", tags=["Tareas"])                


@router.get("/", response_model=list[TaskResponse])                
def get_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = TaskService(db)
    return service.get_all(current_user)


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)  
def create_task(
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = TaskService(db)
    return service.create(task_data, current_user)


@router.get("/{task_id}", response_model=TaskResponse)           
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = TaskService(db)
    return service.get_one(task_id, current_user)


@router.put("/{task_id}", response_model=TaskResponse)             
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = TaskService(db)
    return service.update(task_id, task_data, current_user)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT) 
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    service = TaskService(db)
    service.delete(task_id, current_user)