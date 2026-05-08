"""
Configuration for AI Company SaaS
"""

import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-haiku-4-5-20251001")

# Supabase Configuration (for Phase 3)
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Environment
ENV = os.getenv("ENV", "development")
DEBUG = ENV == "development"

# Plugins
PLUGINS_ROOT = os.getenv(
    "PLUGINS_ROOT",
    os.path.join(os.path.dirname(__file__), "..", "ClaudeEmployees", "knowledge-work-plugins")
)

# Streamlit Configuration
STREAMLIT_PAGE_TITLE = "AI Company"
STREAMLIT_PAGE_ICON = "🤖"
STREAMLIT_LAYOUT = "wide"
STREAMLIT_INITIAL_SIDEBAR_STATE = "expanded"

# API Configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
API_RELOAD = DEBUG

# Validation
if not ANTHROPIC_API_KEY:
    raise ValueError("ANTHROPIC_API_KEY environment variable is required")

# Agent Settings
AGENT_TIMEOUT = 30  # seconds
AGENT_MAX_TOKENS = 4096

# Disclaimer Text
LEGAL_DISCLAIMER = """
**⚖️ DISCLAIMER:** This is an AI assistant and NOT a substitute for professional legal advice.
Always consult with qualified legal professionals for important decisions.
"""

FINANCE_DISCLAIMER = """
**💰 DISCLAIMER:** This is an AI assistant and NOT a substitute for professional financial or accounting advice.
Always consult with qualified professionals for financial decisions.
"""

# Branding
APP_NAME = "AI Company"
APP_SUBTITLE = "Your Virtual Team of Specialists"
APP_VERSION = "1.0.0"
