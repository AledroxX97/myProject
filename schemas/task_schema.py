from datetime import datetime                                        
from typing import Literal                                          

from pydantic import BaseModel                                    


TaskStatus = Literal["pending", "in_progress", "done"]            
TaskPriority = Literal["low", "medium", "high"]                    


class TaskCreate(BaseModel):                                       
    title: str                                                     
    description: str | None = None                                  
    priority: TaskPriority = "medium"                             


class TaskUpdate(BaseModel):                                       
    title: str | None = None                                       
    description: str | None = None                               
    priority: TaskPriority | None = None                          
    status: TaskStatus | None = None                                


class TaskResponse(BaseModel):                                     
    id: int                                                         
    title: str                                                    
    description: str | None                                         
    status: TaskStatus                                              
    priority: TaskPriority                                        
    owner_id: int                                                   
    created_at: datetime                                           
    updated_at: datetime                                           

    model_config = {"from_attributes": True}       