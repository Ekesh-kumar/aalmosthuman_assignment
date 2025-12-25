from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.agent import Agent, AgentCreate
import uuid


def create_agent(
    session: Session,
    agent_data: AgentCreate
) -> Agent:
    
    """
    Docstring for create_agent
    Descritption: Creates a new Agent record in the database.
    :param session: Description
    :type session: Session
    :param agent_data: Description
    :type agent_data: AgentCreate
    :return: Description
    :rtype: Agent
    """

    agent = Agent(
        agent_name=agent_data.agent_name,
        agent_description=agent_data.agent_description,
        agent_system_prompt=agent_data.agent_system_prompt,
        agent_user_prompt=agent_data.agent_user_prompt,
        agent_tool_categories=agent_data.agent_tool_categories,
        thread_id=str(uuid.uuid4())  # backend-generated
    )

    session.add(agent)      # ✅ ORM object
    session.commit()
    session.refresh(agent)

    return agent


def get_agent_by_id(
    session: Session,
    agent_id: int
) -> Optional[Agent]:
    """
    Docstring for get_agent_by_id
    Descritption: Retrieves an Agent record by its ID.
    :param session: Description
    :type session: Session
    :param agent_id: Description
    :type agent_id: int
    :return: Description
    :rtype: Agent | None
    """
    return session.query(Agent).filter(Agent.id == agent_id).first()


def get_agent_by_thread_id(
    session: Session,
    thread_id: str
) -> Optional[Agent]:
    """
    Docstring for get_agent_by_thread_id
    Descritption: Retrieves an Agent record by its thread ID.
    :param session: Description
    :type session: Session
    :param thread_id: Description
    :type thread_id: str
    :return: Description
    :rtype: Agent | None
    """
    return session.query(Agent).filter(Agent.thread_id == thread_id).first()


def update_agent(
    session: Session,
    agent_id: int,
    updated_data: dict
) -> Optional[Agent]:
    """
    Docstring for update_agent
    Descritption: Updates an existing Agent record.
    :param session: Description
    :type session: Session
    :param agent_id: Description
    :type agent_id: int
    :param updated_data: Description
    :type updated_data: dict
    :return: Description
    :rtype: Agent | None
    """
    agent = session.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        return None

    for key, value in updated_data.items():
        setattr(agent, key, value)

    session.commit()
    session.refresh(agent)
    return agent


def delete_agent(
    session: Session,
    agent_id: int
) -> bool:
    """
    Docstring for delete_agent
    Descritption: Deletes an Agent record by its ID.
    :param session: Description
    :type session: Session
    :param agent_id: Description
    :type agent_id: int
    :return: Description
    :rtype: bool
    """
    agent = session.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        return False

    session.delete(agent)
    session.commit()
    return True


def list_agents(
    session: Session
) -> List[Agent]:
    """
    Docstring for list_agents
    Descritption: Retrieves all Agent records from the database.
    :param session: Description
    :type session: Session
    :return: Description
    :rtype: List[Agent]
    """
    return session.query(Agent).all()
