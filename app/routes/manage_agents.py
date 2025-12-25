from fastapi import APIRouter, Depends, HTTPException
from app.dependency.authentication import get_current_user
from app.dependency.data_base import get_session
from sqlmodel import Session
from app.models.agent import Agent, AgentCreate, AgentUpdate
from app.crud.agents_crud import (
    create_agent,
    get_agent_by_id,
    get_agent_by_thread_id,
    update_agent,
    delete_agent,
    list_agents
)
import logging


agents_management_router = APIRouter()

logger = logging.getLogger(__name__)

@agents_management_router.post("/create_agent", response_model=Agent)
async def create_agent_endpoint(
    agent:  AgentCreate,
    session: Session = Depends(get_session),
    current_user=Depends(get_current_user)
):
    """
    Docstring for create_agent_endpoint
    Descritption: Endpoint to create a new Agent.
    :param agent: Representation of agent prameteres to created
    :type agent: AgentCreate
    :param session: Description
    :type session: Session
    :param current_user: Current User object retrived by get_current_user dependency
    :return: Created Agent object
    """
    logger.info(f"User {current_user.email} is created a new agent.")
    return create_agent(session, agent)


@agents_management_router.get("/get_agent/{agent_id}", response_model=Agent)
async def get_agent_endpoint(
    agent_id: int,
    session: Session = Depends(get_session)
):
    """
    Description: Endpoint to get an Agent by its ID.
    :param agent_id: Integer ID of the agent to retrieve
    :type agent_id: int
    :param session: Database session
    :type session: Session
    """
    agent = get_agent_by_id(session, agent_id)
    logger.info(f"Fetched agent with ID {agent_id}.")
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent


@agents_management_router.get("/get_agent_by_thread/{thread_id}", response_model=Agent)
async def get_agent_by_thread_endpoint(
    thread_id: str,
    session: Session = Depends(get_session)
):
    """
    Docstring for get_agent_by_thread_endpoint
    Descritption: Endpoint to get an Agent by its thread ID.
    :param thread_id: Thread ID of the agent to retrieve
    :type thread_id: str
    :param session: Database session
    :type session: Session
    """
    agent = get_agent_by_thread_id(session, thread_id)
    logger.info(f"Fetched agent with thread ID {thread_id}.")
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent


@agents_management_router.put("/update_agent/{agent_id}", response_model=Agent)
async def update_agent_endpoint(
    agent_id: int,
    agent_in: AgentUpdate,
    session: Session = Depends(get_session),
    current_user=Depends(get_current_user)
):
    """
    Docstring for update_agent_endpoint
    Descritption: Endpoint to update an existing Agent.

    :param agent_id: Integer ID of the agent to update
    :type agent_id: int
    :param agent_in: Data to update the agent with
    :type agent_in: AgentUpdate
    :param session: Database session
    :type session: Session
    :param current_user: Current User object retrived by get_current_user dependency
    """
    agent = session.get(Agent, agent_id)
    logger.info(f"User {current_user.email} is updating agent with ID {agent_id}.")
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    for key, value in agent_in.model_dump(exclude_unset=True).items():
        setattr(agent, key, value)

    session.commit()
    session.refresh(agent)
    return agent


@agents_management_router.delete("/delete_agent/{agent_id}")
async def delete_agent_endpoint(
    agent_id: int,
    session: Session = Depends(get_session),
    current_user=Depends(get_current_user)
):
    """
    Docstring for delete_agent_endpoint
    Descritption: Endpoint to delete an Agent by its ID.

    :param agent_id: Integer ID of the agent to delete
    :type agent_id: int
    :param session: Database session
    :type session: Session
    :param current_user: Current User object retrived by get_current_user dependency
    """
    success = delete_agent(session, agent_id)
    logger.info(f"User {current_user.email} is deleting agent with ID {agent_id}.")
    
    if not success:
        raise HTTPException(status_code=404, detail="Agent not found")
    return {"message": "Agent deleted successfully"}


@agents_management_router.get("/list_agents", response_model=list[Agent])
async def list_agents_endpoint(
    session: Session = Depends(get_session)
):
    """
    Docstring for list_agents_endpoint
    Descritption: Endpoint to list all Agents.
    
    :param session: Database session
    :type session: Session
    """
    logger.info("Listing all agents.")
    return list_agents(session)
