import json, time
from pathlib import Path

TEMP_LOG_FILE = Path('temp_log.json') #stores temp intervals in a loog

def load_temp_log():#returns placeholder if file is corrupt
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
    if log and time.time() - log[-1]['timestamp'] < 15: #15 second cooldown log
        return
    log.append({'temp': temp, 'timestamp': time.time()}) 
    save_temp_log(log[-290:]) #stores the last 290 readings from the DHT Sensor
    
def get_recent_log(mins=1):#loads range of temp_log
    log = load_temp_log()
    cutoff = time.time() - (mins * 3600) 
    return [entry for entry in log if entry['timestamp'] >= cutoff]