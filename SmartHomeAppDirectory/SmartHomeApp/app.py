from flask import Flask, render_template, Response, jsonify
from picamera2 import Picamera2
import cv2
import threading
import time
from io import BytesIO

# creates webpage
app = Flask(__name__, template_folder='pages')

# USB camera
picam2 = Picamera2()

# camera resolution 
camera_config = picam2.create_video_configuration(
    main={"size": (1280, 720), "format": "XRGB8888"}
)
picam2.configure(camera_config)
picam2.start()


time.sleep(2)

# if camera is running ?
camera_active = True
# this isnt right - check documentation later - REMINDER!!
kasa_states = {
    'socket1': {'kasa': 1, 'state': False},
    'socket2': {'kasa': 2, 'state': False},
    'socket3': {'kasa': 3, 'state': False},
    'socket4': {'kasa': 4, 'state': False}
}

# captures frames from camera - formatting needed 
#  - !!!CHECK ERROR with displaying image on page 

def generate_frames():
    
    while camera_active:
        # get frames into array
        frame = picam2.capture_array()        
        # frame = jpeg, stores it in buffer - ret boolean
        ret, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
        
        if not ret:
            continue
   
        frame_bytes = buffer.tobytes()
        
        # pause function - should do one frame?
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/api/camera/status')
def camera_status():
    return jsonify({
        'status': 'active' if camera_active else 'inactive',
        'resolution': '1280x720',
        'fps': 30,
        'interface': 'USB'
    })

# NOT FINISHED.
@app.route('/api/kasa/<socket_id>/toggle', methods=['POST'])
def toggle_kasa(socket_id):
    # kasa plug control - try finish for demo if not leave it till after - use README in documentation
    if socket_id in kasa_states:
        kasa_states[socket_id]['state'] = not kasa_states[socket_id]['state']
        return jsonify({
            'socket': socket_id,
            'state': kasa_states[socket_id]['state'],
            'kasa': kasa_states[socket_id]['kasa']
        })
    return jsonify({'error': 'Socket not found'}), 404

@app.route('/api/kasa/status')
def gpio_status():
    return jsonify(kasa_states)

if __name__ == '__main__':
    try:
        app.run(host='0.0.0.0', port=5000, threaded=True)
    finally:
        picam2.stop()