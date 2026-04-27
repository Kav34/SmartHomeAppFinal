import cv2, time


# USB camera initalisation
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)#res of camera


time.sleep(2)#lets camera load

# if camera is running ?
camera_active = True

# captures frames from camera - formatting needed
# Camera lags when user goes from one page to another then back to dashboard/camera page
def generate_frames():
    while camera_active:
        ret, frame = cap.read()#gets the latest frame
        if not ret:
            continue

        ret, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 85])#encodes frame as jpg
        if not ret:
            continue
   
        frame_bytes = buffer.tobytes()#converts image into bytes for HTTP transmission
        
        # pause function - 
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')#Seperates each image and sends the image
        
        

def camera_status():
    return {
        'status': 'active' if camera_active else 'inactive',
        'resolution': '1280x720',
        'fps': 30,
        'interface': 'USB'
    }
    
def release():
    cap.release()