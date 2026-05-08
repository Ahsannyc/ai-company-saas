import os
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from backend.core.claude_client import ClaudeClient
from backend.core.prompt_builder import PromptBuilder
from backend.core.conversation import ConversationManager
from backend.agents.loader import AgentLoader
from backend.agents.registry import AGENTS_REGISTRY

# Load environment variables
load_dotenv()

# Initialize FastAPI
app = FastAPI(title="AI Company SaaS", version="1.0.0")

# Add CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize core components
PLUGINS_ROOT = os.getenv(
    "PLUGINS_ROOT",
    str(Path(__file__).parent.parent.parent / "ClaudeEmployees" / "knowledge-work-plugins")
)

claude_client = ClaudeClient(api_key=os.getenv("ANTHROPIC_API_KEY"))
prompt_builder = PromptBuilder(PLUGINS_ROOT)
agent_loader = AgentLoader(PLUGINS_ROOT)
conversation_manager = ConversationManager()


# Pydantic models for API requests/responses
class ChatRequest(BaseModel):
    agent: str
    skill: str = None
    message: str
    session_id: str


class ChatResponse(BaseModel):
    agent: str
    skill: str
    response: str
    session_id: str


class SkillInfo(BaseModel):
    name: str
    description: str
    argument_hint: str = ""


class AgentInfo(BaseModel):
    name: str
    display_name: str
    description: str
    icon: str
    skills: list


# Routes
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok"}


@app.get("/agents")
async def get_agents():
    """List all 15 agents"""
    agents = []
    for agent_name, agent_info in AGENTS_REGISTRY.items():
        agents.append({
            "name": agent_name,
            "display_name": agent_info["display_name"],
            "description": agent_info["description"],
            "icon": agent_info["icon"]
        })
    return {"agents": agents}


@app.get("/agents/{agent_name}/skills")
async def get_agent_skills(agent_name: str):
    """Get all skills for an agent"""
    if agent_name not in AGENTS_REGISTRY:
        raise HTTPException(status_code=404, detail=f"Agent '{agent_name}' not found")

    try:
        agent_config = agent_loader.load_agent(agent_name)
        skills = []

        for skill in agent_config.invocable_skills:
            skills.append({
                "name": skill.name,
                "description": skill.description,
                "argument_hint": skill.argument_hint
            })

        return {
            "agent": agent_name,
            "skills": skills
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading agent: {str(e)}")


@app.post("/chat")
async def chat(request: ChatRequest) -> ChatResponse:
    """Send a message to an agent"""
    if request.agent not in AGENTS_REGISTRY:
        raise HTTPException(status_code=404, detail=f"Agent '{request.agent}' not found")

    try:
        # Load agent
        agent_config = agent_loader.load_agent(request.agent)

        # Build system prompt for the skill
        system_prompt = prompt_builder.build_system_prompt(request.agent, request.skill)

        # Get conversation history
        messages = conversation_manager.get_history(request.session_id)

        # Get response from Claude
        response_text = claude_client.chat(
            system_prompt=system_prompt,
            messages=messages,
            user_input=request.message
        )

        # Store messages in history
        conversation_manager.add_message(request.session_id, "user", request.message)
        conversation_manager.add_message(request.session_id, "assistant", response_text)

        return ChatResponse(
            agent=request.agent,
            skill=request.skill or "default",
            response=response_text,
            session_id=request.session_id
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")


@app.get("/conversation/{session_id}")
async def get_conversation(session_id: str):
    """Get conversation history for a session"""
    history = conversation_manager.get_all_messages(session_id)
    return {"session_id": session_id, "messages": history}


@app.delete("/conversation/{session_id}")
async def clear_conversation(session_id: str):
    """Clear conversation history"""
    conversation_manager.clear_history(session_id)
    return {"status": "cleared", "session_id": session_id}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
