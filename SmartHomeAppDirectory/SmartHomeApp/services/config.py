#config.json file structure
import json
from pathlib import Path

CONFIG_FILE = Path('config.json')

def load_config():
    if not CONFIG_FILE.exists():
        return {
            'user_email': '',
            'email_notifications': False,
            'browser_notifications': True,
            'tapo_username': '',
            'tapo_password': '',
            'plug_ip': ''            
        }
    return json.loads(CONFIG_FILE.read_text())

def save_config(data):
    CONFIG_FILE.write_text(json.dumps(data, indent=2))