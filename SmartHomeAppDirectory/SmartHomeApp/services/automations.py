import json, time, asyncio, threading, smtplib, cv2
from pathlib import Path
from flask import Flask, Blueprint, jsonify, Response, render_template, request
from services.devices.smart_plug import get_plug
from services.devices.temp_sensor import DHT_SENSOR
from gpiozero import MotionSensor
from datetime import datetime
from services.config import load_config, save_config
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from services.devices.camera import cap


# --- Email Notification ---

latest_event = {
    'type' : None,
    'message' : None,
    'timestamp' : None
}

def send_event(event_type, message):
    global latest_event
    latest_event = {
        'type' : event_type,
        'message' : message,
        'timestamp' : time.time()
    }
    config = load_config()
    if config.get('email_notifications') and config.get('user_email'):
        send_notification_email(config['user_email'], message)
    
    


def send_notification_email(to_mail, message):#email function for motion detected
    try:
        from_mail = 'smarthomepi234@gmail.com'
        email_pass = 'befh hpzl tfwk yasb'
        
        msg = MIMEMultipart()#to send multiple things in an email
        msg['From'] = from_mail
        msg['To'] = to_mail
        msg['Subject'] = 'E-Home: Motion Has Been Detected'        
        msg.attach(MIMEText(f"{message}\n\nMotion Picture attached", 'plain'))
        
        frame_bytes = capture_frame()
        if frame_bytes:
            image = MIMEImage(frame_bytes, name='picture.jpg')
            image.add_header('Content-Disposition', 'attachment', filename='motion.jpg')
            msg.attach(image)
        
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(from_mail, email_pass)
        server.sendmail(from_mail, to_mail, msg.as_string())
        server.close()
        print(f"EMAIL SENTTTTTTTTTTTTT {to_mail}")
    except Exception as e:
        print(f"EMAIL DID NOTTTT SENDDDDDD{e}")
        

def capture_frame():
    ret, frame = cap.read()
    if not ret:
        return None
    ret, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
    if not ret:
        return None
    return buffer.tobytes()
    
    
#gets a frame from camera then should attach to email function and send as an image

# return video location
#Stop video
        

# ----- Automation Functions ----- 

AUTOMATIONS_FILE = Path('automations.json')

# loads json automation file
def load_automations():
    if AUTOMATIONS_FILE.exists():
        return json.loads(AUTOMATIONS_FILE.read_text())
    return []

# saves automations to json file
def save_automations(automations):
    AUTOMATIONS_FILE.write_text(json.dumps(automations, indent=2))
    


#@app.route('/api/automations', methods=['POST']) automation.json setup
def create_automations(data):
    data = request.get_json()
    automations = load_automations()
    automation = {
        'id' : str(time.time()),
        'enabled' : True,
        'when' : data['when'],
        'has' : data['has'],
        'then' : data['then'],
        'label' : data.get('label', '')
    }
    automations.append(automation)
    save_automations(automations)
    return automation


#@app.route('/api/automations/<automation_id>', methods=['DELETE'])
def delete_automation(automation_id):
    automations = [a for a in load_automations() if a['id'] != automation_id]
    save_automations(automations)
#    return jsonify({'success' : True})


#@app.route('/api/automations/<automation_id>/toggle', methods=['POST'])
def toggle_automation(automation_id):
    automations = load_automations()
    for a in automations:
        if a['id'] == automation_id:
            a['enabled'] = not a['enabled']
    save_automations(automations)
#    return jsonify({'success' : True})


def run_automations():
    print("APP -------------startrun_automations_automation_engine()")
    pir = MotionSensor(21)
    schedule_executed_today = set()
    print("[AUTOMATION STARTED]")
      
    while True:
        try:
            now = datetime.now()
            current_time = now.strftime('%H:%M') #SCHEDULE AUTOMATION (Any TIME of day)
            today = now.strftime('%Y-%m-%d')
            
            automations = load_automations()
            for auto in automations:
                if not auto.get('enabled'):
                    continue

                triggered = False

                if auto['when'] == 'temp':#gets operator and numeric value for temperature
                    try:
                        temp = DHT_SENSOR.temperature
                        op, val = auto['has'][0], float(auto['has'][1:])
                        if op == '>' and temp > val:
                            triggered = True
                        elif op == '<' and temp < val:
                            triggered = True
                    except RuntimeError as e:
                        print(f"[Automation] DHT failed: {e}")
                        continue
          
                elif auto['when'] == 'motion':
                    triggered = pir.motion_detected#if motion is detected trigger and send an event for email
                    if triggered:
                        send_event('motion', 'Motion Has Been Detected.')
                    print(f"[Automation] Motion pin state: {triggered}")
                    
                elif auto['when'] == 'schedule':
                    schedule_key = f"{auto['id']}-{today}"
                    if current_time == auto['has'] and schedule_key not in schedule_executed_today:
                        triggered = True 
                        schedule_executed_today.add(schedule_key)
                        
                print(f"[Automation] '{auto['label']}' triggered={triggered}")

                if triggered:
                    print(f"[Automation] Firing action: {auto['when'] } - {auto['then']}")

                    async def fire(action=auto['then']): 
                        dev = await get_plug()
                        try:
                            if action == 'plug_on':                                
                                await dev.turn_on()
                                time.sleep(2)
                            elif action == 'plug_off':
                                await dev.turn_off()
                                time.sleep(2)
                            print(f"[Automation] Action complete: {action}")
                        finally:
                            await dev.protocol.close()
                    asyncio.run(fire())

        except Exception as e:
            print(f"Automation engine error: {e}")

        time.sleep(5)
        
        

def start_automation_engine():
    print("AUTOMATION -------------start_automation_engine()yyyyyyyyyyyyyyyyyyyyyyyy")
    automation_thread = threading.Thread(target=run_automations, daemon=True)
    automation_thread.start()

def MOTION(PIR_PIN):
     print("Motion Detected.5555555555555555555555")
