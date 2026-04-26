import cv2, asyncio, os, time, adafruit_dht, board, json
from flask import Flask, jsonify, render_template, Response, request
from kasa import Discover
from dotenv import load_dotenv
import threading
from io import BytesIO
from pathlib import Path
from routes.devices import devices_bp
from routes.automations import automations_bp
from services.devices.camera import release
from services.automations import start_automation_engine

#load_dotenv()

# creates webpage
app = Flask(__name__, template_folder='pages')
print("MAIN -------------start_automation_engine()xxxxxxxxxxxxxxxxxxxxxxx")
start_automation_engine()

app.register_blueprint(devices_bp)
app.register_blueprint(automations_bp)


        
# default route to index page / dashboard (temp until login page complete)
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/automation')
def automation():
    return render_template('automation.html')

@app.route('/settings')
def settings():
    return render_template('settings.html')



if __name__ == '__main__':
    
    try:
        app.run(host='0.0.0.0', port=5000, threaded=True)
    finally:
        release()

        
        

     