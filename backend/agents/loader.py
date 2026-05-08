from dataclasses import dataclass
from typing import List
from backend.core.prompt_builder import PromptBuilder, SkillPrompt
from backend.agents.registry import get_agent_folder, AGENTS_REGISTRY


@dataclass
class AgentConfig:
    """Configuration for a single agent"""
    name: str
    display_name: str
    description: str
    icon: str
    invocable_skills: List[SkillPrompt]
    background_skills: List[SkillPrompt]


class AgentLoader:
    """Loads agents from the plugins folder"""

    def __init__(self, plugins_root: str):
        self.plugins_root = plugins_root
        self.prompt_builder = PromptBuilder(plugins_root)
        self._agent_cache = {}

    def load_agent(self, agent_name: str) -> AgentConfig:
        """Load a single agent with all its skills"""
        if agent_name in self._agent_cache:
            return self._agent_cache[agent_name]

        agent_folder = get_agent_folder(agent_name)
        agent_metadata, invocable_skills, background_skills = self.prompt_builder.load_agent_skills(
            agent_folder
        )

        registry_entry = AGENTS_REGISTRY.get(agent_name, {})

        config = AgentConfig(
            name=agent_name,
            display_name=registry_entry.get("display_name", agent_name.title()),
            description=registry_entry.get("description", agent_metadata.get("description", "")),
            icon=registry_entry.get("icon", "🤖"),
            invocable_skills=invocable_skills,
            background_skills=background_skills
        )

        self._agent_cache[agent_name] = config
        return config

    def get_all_agents(self) -> List[AgentConfig]:
        """Load all 15 agents"""
        agents = []
        for agent_name in AGENTS_REGISTRY.keys():
            try:
                agents.append(self.load_agent(agent_name))
            except Exception as e:
                print(f"Error loading agent {agent_name}: {e}")
        return agents
