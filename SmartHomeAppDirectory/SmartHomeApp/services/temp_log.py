import json, time
from pathlib import Path

TEMP_LOG_FILE = Path('temp_log.json') #stores temp intervals in a loog

def load_temp_log():
    if not TEMP_LOG_FILE.exists():
        return []
    content = TEMP_LOG_FILE.read_text().strip()
    if not content:
        return []
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return []
    
def save_temp_log(log):
    TEMP_LOG_FILE.write_text(json.dumps(log, indent=2))
    
def log_temperature(temp):
    log = load_temp_log()
    log.append({'temp': temp, 'timestamp': time.time()}) #only stores temp as humidity val doesnt rlly change much
    save_temp_log(log[-250:]) #saves the last amount of readings butt prob check display???
    
def get_recent_log(mins=1):
    log = load_temp_log()
    cutoff = time.time() - (mins * 3600) # CHECK NUMBER AND CHANGE VARIABLE NUMBer fix 
    return [entry for entry in log if entry['timestamp'] >= cutoff]