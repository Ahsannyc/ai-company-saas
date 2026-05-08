# Registry of all 15 agents and their paths in the plugins folder
# Maps agent name -> folder name (they may differ in naming)

AGENTS_REGISTRY = {
    "customer-support": {
        "folder": "customer-support",
        "display_name": "Customer Support",
        "icon": "🎧",
        "description": "Triage tickets, draft responses, escalate issues, and build knowledge bases."
    },
    "sales": {
        "folder": "sales",
        "display_name": "Sales",
        "icon": "💼",
        "description": "Research prospects, prep for calls, manage pipeline, draft outreach."
    },
    "legal": {
        "folder": "legal",
        "display_name": "Legal",
        "icon": "⚖️",
        "description": "Review contracts, triage NDAs, navigate compliance, assess risk."
    },
    "finance": {
        "folder": "finance",
        "display_name": "Finance",
        "icon": "💰",
        "description": "Prep journal entries, reconcile accounts, generate statements, analyze variances."
    },
    "marketing": {
        "folder": "marketing",
        "display_name": "Marketing",
        "icon": "📣",
        "description": "Draft content, plan campaigns, enforce brand voice, report on performance."
    },
    "human-resources": {
        "folder": "human-resources",
        "display_name": "Human Resources",
        "icon": "👥",
        "description": "Streamline recruiting, onboarding, reviews, compensation, policy guidance."
    },
    "product-management": {
        "folder": "product-management",
        "display_name": "Product Management",
        "icon": "🎯",
        "description": "Write specs, plan roadmaps, synthesize research, keep stakeholders updated."
    },
    "engineering": {
        "folder": "engineering",
        "display_name": "Engineering",
        "icon": "⚙️",
        "description": "Standups, code review, architecture, incidents, documentation."
    },
    "data": {
        "folder": "data",
        "display_name": "Data",
        "icon": "📊",
        "description": "Write SQL, analyze datasets, build dashboards, validate data."
    },
    "operations": {
        "folder": "operations",
        "display_name": "Operations",
        "icon": "🏗️",
        "description": "Vendor management, process docs, change management, capacity planning."
    },
    "productivity": {
        "folder": "productivity",
        "display_name": "Productivity",
        "icon": "✅",
        "description": "Manage tasks, plan your day, build context memory, sync with tools."
    },
    "design": {
        "folder": "design",
        "display_name": "Design",
        "icon": "🎨",
        "description": "Design critique, accessibility audits, UX writing, research synthesis."
    },
    "enterprise-search": {
        "folder": "enterprise-search",
        "display_name": "Enterprise Search",
        "icon": "🔍",
        "description": "Search across all company tools — email, chat, docs, wikis."
    },
    "bio-research": {
        "folder": "bio-research",
        "display_name": "Bio Research",
        "icon": "🧬",
        "description": "Literature search, genomics analysis, target prioritization for life sciences."
    },
    "cowork-plugin-management": {
        "folder": "cowork-plugin-management",
        "display_name": "Plugin Management",
        "icon": "🔧",
        "description": "Create and customize plugins for your organization."
    }
}


def get_agent_list():
    """Return list of all agents with metadata"""
    return AGENTS_REGISTRY


def get_agent(agent_name: str):
    """Get metadata for a single agent"""
    return AGENTS_REGISTRY.get(agent_name)


def get_agent_folder(agent_name: str) -> str:
    """Get the folder name for an agent"""
    agent = AGENTS_REGISTRY.get(agent_name)
    if agent:
        return agent["folder"]
    return agent_name
