from sqlmodel import SQLModel, Field
from typing import Optional, List
from sqlalchemy import Column, Text, JSON
import uuid


class Agent(SQLModel, table=True):
    """
    Description: Represents an AI Agent data with its configuration and metadata.
    """
    id: Optional[int] = Field(default=None, primary_key=True)

    # UUID stored as string
    thread_id: str = Field(
        default_factory=lambda: str(uuid.uuid4()),
        index=True,
        unique=True
    )

    agent_name: str = Field(index=True)
    agent_description: Optional[str] = Field(default=None)

    agent_system_prompt: str = Field(sa_column=Column(Text))
    agent_user_prompt: str = Field(sa_column=Column(Text))

    # List of strings → stored as JSON
    agent_tool_categories: List[str] = Field(
        sa_column=Column(JSON)
    )


class AgentCreate(SQLModel):
    agent_name: str
    agent_description: Optional[str] = None
    agent_system_prompt: str
    agent_user_prompt: str
    agent_tool_categories: List[str]


class AgentUpdate(SQLModel):
    agent_name: Optional[str] = None
    agent_description: Optional[str] = None
    agent_system_prompt: Optional[str] = None
    agent_user_prompt: Optional[str] = None
    agent_tool_categories: Optional[List[str]] = None
