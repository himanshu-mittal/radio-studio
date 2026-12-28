from pathlib import Path
import json
p=Path(__file__).resolve().parent
(p/'.mcp.json').write_text(json.dumps({'mcpServers':{'radio-studio':{'command':str(p/'.venv/bin/python'),'args':[str(p/'director.py')]}}},indent=2))
