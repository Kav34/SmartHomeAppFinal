"""
INTEGRTED INTO MAIN SYSTEM + Fixed as it uses incompatible library
#import RPi.GPIO as GPIO
import time
import smtplib

#GPIO.setmode(GPIO.BCM)
#PIR_PIN = 18
#GPIO.setup(PIR_PIN, GPIO.IN)

last_email_time = 0
email_cooldown = 150

def send_email( alerttext):

    fromaddr = 'smarthomepi234@gmail.com'  # from address 
    toaddr = 'smartuserpi234@outlook.com'  # to address
    email_pass = 'befh hpzl tfwk yasb'  # password
    elogin = 'smarthomepi234'  # login ID 

    try:
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(fromaddr, email_pass)
        server.sendmail(fromaddr, toaddr, alerttext)
        server.close()
        print("email sent successfully")
    except Exception as e:
        print("Email failed:", e)


#def MOTION(PIR_PIN):
    global last_email_time
    current_time = time.time()
    
    if current_time - last_email_time >= email_cooldown:
        print("Motion Detected.")
        send_email("Motion in Bed Room!")
        last_email_time = current_time
    else:
        print("Motion detected (email cooldown)")

print("PIR Module Test (CTRL+C to exit)")
time.sleep(2)
print("Ready")


try:
#    GPIO.add_event_detect(PIR_PIN, GPIO.RISING, callback=MOTION)
    while 1:
        time.sleep(100)
except KeyboardInterrupt:   
    print(" Quit")
 
#GPIO.cleanup()
"""