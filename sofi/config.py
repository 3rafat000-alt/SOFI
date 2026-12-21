from pathlib import Path
import os
HOST=os.getenv("SOFI_HOST","127.0.0.1")
PORT=int(os.getenv("SOFI_PORT","8765"))
STATE=Path(os.getenv("SOFI_STATE_DIR","~/.local/share/sofi")).expanduser()
PROJECTS=Path(os.getenv("SOFI_PROJECTS_DIR","~/sofi-projects")).expanduser()
EXECUTION=os.getenv("SOFI_EXECUTION_ENABLED","false").lower()=="true"
OPENCODE=os.getenv("OPENCODE_BIN","opencode")
TIMEOUT=int(os.getenv("SOFI_AGENT_TIMEOUT","1800"))
