import os
import re
from pathlib import Path
from typing import Dict, List, Tuple
import yaml


class SkillPrompt:
    """Represents a single skill loaded from SKILL.md"""
    def __init__(self, name: str, description: str, content: str, user_invocable: bool = True, argument_hint: str = ""):
        self.name = name
        self.description = description
        self.content = content
        self.user_invocable = user_invocable
        self.argument_hint = argument_hint


class PromptBuilder:
    """Reads SKILL.md files and builds system prompts for agents"""

    def __init__(self, plugins_root: str):
        self.plugins_root = Path(plugins_root)

    def _read_skill_file(self, skill_path: Path) -> Tuple[Dict, str]:
        """Read and parse a SKILL.md file. Returns (frontmatter_dict, markdown_body)"""
        with open(skill_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Parse YAML frontmatter
        if content.startswith('---'):
            parts = content.split('---', 2)
            if len(parts) >= 3:
                frontmatter_text = parts[1]
                markdown_body = parts[2].strip()
                try:
                    frontmatter = yaml.safe_load(frontmatter_text) or {}
                except yaml.YAMLError:
                    frontmatter = {}
                return frontmatter, markdown_body

        return {}, content

    def _replace_connectors(self, text: str) -> str:
        """Replace ~~category placeholders with 'No tool connected'"""
        return re.sub(r'~~\w+', 'No tool connected', text)

    def load_agent_skills(self, agent_name: str) -> Tuple[Dict, List[SkillPrompt], List[SkillPrompt]]:
        """
        Load all skills for an agent.
        Returns: (agent_metadata, invocable_skills, background_skills)
        """
        agent_dir = self.plugins_root / agent_name

        if not agent_dir.exists():
            raise FileNotFoundError(f"Agent directory not found: {agent_dir}")

        # Load agent metadata from .claude-plugin/plugin.json
        plugin_json_path = agent_dir / '.claude-plugin' / 'plugin.json'
        agent_metadata = {}
        if plugin_json_path.exists():
            import json
            with open(plugin_json_path, 'r', encoding='utf-8') as f:
                agent_metadata = json.load(f)

        # Load all SKILL.md files
        skills_dir = agent_dir / 'skills'
        invocable_skills = []
        background_skills = []

        if skills_dir.exists():
            # Recursively find all SKILL.md files
            for skill_md_path in skills_dir.rglob('SKILL.md'):
                frontmatter, markdown_body = self._read_skill_file(skill_md_path)

                skill_name = frontmatter.get('name', skill_md_path.parent.name)
                description = frontmatter.get('description', '')
                user_invocable = frontmatter.get('user-invocable', True)
                argument_hint = frontmatter.get('argument-hint', '')

                # Replace connector placeholders
                markdown_body = self._replace_connectors(markdown_body)

                skill = SkillPrompt(
                    name=skill_name,
                    description=description,
                    content=markdown_body,
                    user_invocable=user_invocable,
                    argument_hint=argument_hint
                )

                if user_invocable:
                    invocable_skills.append(skill)
                else:
                    background_skills.append(skill)

        # Also load commands/ if they exist (e.g., product-management/commands/)
        commands_dir = agent_dir / 'commands'
        if commands_dir.exists():
            for cmd_md_path in commands_dir.glob('*.md'):
                frontmatter, markdown_body = self._read_skill_file(cmd_md_path)

                skill_name = frontmatter.get('name', cmd_md_path.stem)
                description = frontmatter.get('description', '')
                user_invocable = frontmatter.get('user-invocable', True)
                argument_hint = frontmatter.get('argument-hint', '')

                markdown_body = self._replace_connectors(markdown_body)

                skill = SkillPrompt(
                    name=skill_name,
                    description=description,
                    content=markdown_body,
                    user_invocable=user_invocable,
                    argument_hint=argument_hint
                )

                if user_invocable:
                    invocable_skills.append(skill)
                else:
                    background_skills.append(skill)

        return agent_metadata, invocable_skills, background_skills

    def build_system_prompt(self, agent_name: str, skill_name: str = None) -> str:
        """
        Build complete system prompt for an agent + skill.
        If skill_name is None, includes all skills in prompt.
        """
        agent_metadata, invocable_skills, background_skills = self.load_agent_skills(agent_name)

        # Start with agent description
        agent_desc = agent_metadata.get('description', f'You are a {agent_name} agent')
        prompt = f"# {agent_metadata.get('name', agent_name).title()} Agent\n\n{agent_desc}\n\n"

        # Add background skills (always included as context)
        if background_skills:
            prompt += "## Background Knowledge\n\n"
            for skill in background_skills:
                prompt += f"### {skill.name}\n{skill.content}\n\n"

        # If specific skill requested, add only that skill
        if skill_name:
            selected_skill = next((s for s in invocable_skills if s.name == skill_name), None)
            if selected_skill:
                prompt += f"## Current Task: {selected_skill.name}\n\n"
                prompt += f"Description: {selected_skill.description}\n\n"
                if selected_skill.argument_hint:
                    prompt += f"Input format: {selected_skill.argument_hint}\n\n"
                prompt += selected_skill.content
        else:
            # Add all invocable skills
            prompt += "## Available Skills\n\n"
            for skill in invocable_skills:
                prompt += f"### {skill.name}\n**Description:** {skill.description}\n"
                if skill.argument_hint:
                    prompt += f"**Input:** {skill.argument_hint}\n"
                prompt += f"\n{skill.content}\n\n"

        # Add disclaimer for legal/finance
        if agent_name in ['legal', 'finance']:
            prompt += "\n\n## IMPORTANT DISCLAIMER\n"
            prompt += "This is an AI assistant and NOT a substitute for professional legal, financial, or accounting advice. "
            prompt += "Always consult with qualified professionals for critical decisions. AI responses may contain errors."

        return prompt
