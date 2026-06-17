from datetime import datetime                                        

from sqlalchemy import String, Text, DateTime, ForeignKey, func    
from sqlalchemy.orm import Mapped, mapped_column, relationship      

from config.database import Base     
                      


class Task(Base):                                                    
    __tablename__ = "tasks"                                         

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)             
    title: Mapped[str] = mapped_column(String(255), nullable=False)                   
    description: Mapped[str | None] = mapped_column(Text, nullable=True)             
    status: Mapped[str] = mapped_column(String(50), default="pending")                
    priority: Mapped[str] = mapped_column(String(50), default="medium")               
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)     
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now()) 
    updated_at: Mapped[datetime] = mapped_column(                                     
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
    )

    owner : Mapped["User"] = relationship("User", back_populates="tasks") 