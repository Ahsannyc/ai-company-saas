#!/usr/bin/env python3
"""
Test script to verify the core engine works.
Reads the customer-support plugin and builds a system prompt.
"""

import os
import sys
from pathlib import Path
import io

# Fix encoding for Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from backend.core.prompt_builder import PromptBuilder
from backend.agents.loader import AgentLoader

def test_prompt_builder():
    """Test the PromptBuilder"""
    print("=" * 80)
    print("PHASE 1 TEST: Core Engine Verification")
    print("=" * 80)

    # Path to plugins
    plugins_root = Path(__file__).parent.parent / "ClaudeEmployees" / "knowledge-work-plugins"

    if not plugins_root.exists():
        print(f"ERROR: Plugins root not found at {plugins_root}")
        print("Make sure knowledge-work-plugins is cloned in the parent directory")
        return False

    print(f"\n✓ Plugins folder found: {plugins_root}\n")

    # Initialize PromptBuilder
    prompt_builder = PromptBuilder(str(plugins_root))
    print("✓ PromptBuilder initialized\n")

    # Load customer-support agent
    print("Loading customer-support agent...")
    try:
        agent_metadata, invocable_skills, background_skills = prompt_builder.load_agent_skills("customer-support")
        print(f"✓ Agent loaded successfully\n")
        print(f"  - Agent name: {agent_metadata.get('name', 'customer-support')}")
        print(f"  - Description: {agent_metadata.get('description', 'N/A')[:100]}...")
        print(f"  - Invocable skills: {len(invocable_skills)}")
        print(f"  - Background skills: {len(background_skills)}\n")

        # List all skills
        print("Invocable Skills:")
        for skill in invocable_skills:
            print(f"  - {skill.name}: {skill.description[:60]}...")

        if background_skills:
            print("\nBackground Skills:")
            for skill in background_skills:
                print(f"  - {skill.name}: {skill.description[:60]}...")

    except Exception as e:
        print(f"ERROR loading agent: {e}")
        import traceback
        traceback.print_exc()
        return False

    # Build system prompt
    print("\n" + "=" * 80)
    print("Building system prompt for customer-support agent...")
    print("=" * 80 + "\n")

    try:
        system_prompt = prompt_builder.build_system_prompt("customer-support", skill_name="ticket-triage")
        print("✓ System prompt built successfully\n")
        print(f"System prompt length: {len(system_prompt)} characters\n")
        print("FIRST 500 CHARACTERS OF SYSTEM PROMPT:\n")
        print("-" * 80)
        print(system_prompt[:500])
        print("\n" + "-" * 80)
        print("...(truncated)\n")

    except Exception as e:
        print(f"ERROR building prompt: {e}")
        import traceback
        traceback.print_exc()
        return False

    # Test AgentLoader
    print("=" * 80)
    print("Testing AgentLoader...")
    print("=" * 80 + "\n")

    try:
        loader = AgentLoader(str(plugins_root))
        agent_config = loader.load_agent("customer-support")

        print(f"✓ Agent loaded via AgentLoader\n")
        print(f"  - Display name: {agent_config.display_name}")
        print(f"  - Icon: {agent_config.icon}")
        print(f"  - Invocable skills: {len(agent_config.invocable_skills)}")

        print("\nSkills:")
        for skill in agent_config.invocable_skills:
            print(f"  - {skill.name}")

    except Exception as e:
        print(f"ERROR in AgentLoader: {e}")
        import traceback
        traceback.print_exc()
        return False

    # Test listing all agents
    print("\n" + "=" * 80)
    print("Testing all 15 agents...")
    print("=" * 80 + "\n")

    try:
        all_agents = loader.get_all_agents()
        print(f"✓ Loaded {len(all_agents)} agents\n")

        for agent in all_agents[:5]:  # Show first 5
            print(f"  {agent.icon} {agent.display_name} ({len(agent.invocable_skills)} skills)")

        if len(all_agents) > 5:
            print(f"  ... and {len(all_agents) - 5} more agents")

    except Exception as e:
        print(f"ERROR loading all agents: {e}")
        import traceback
        traceback.print_exc()
        return False

    print("\n" + "=" * 80)
    print("✓ ALL TESTS PASSED")
    print("=" * 80)
    print("\nPhase 1 Core Engine is working correctly!")
    print("Next steps:")
    print("  1. Set up your .env file with ANTHROPIC_API_KEY")
    print("  2. Run: pip install -r requirements.txt")
    print("  3. Run: python -m uvicorn backend.main:app --reload")
    print("  4. Visit: http://localhost:8000/docs to test the API")

    return True


if __name__ == "__main__":
    success = test_prompt_builder()
    sys.exit(0 if success else 1)
