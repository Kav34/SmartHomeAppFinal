# E-HOME - A Smart Home App

## List of All the Files inside SmartHomeApp
- devices -> sensor.py
- pages -> automation.html, index.html, settings.html
- routes -> automations.py, devices.py
- services -> camera.py, smart_plug.py, temp_sensor.py, automations.py, config.py, temp_log.py
- static -> settings.css, style.css, automation.js, main.js
- images -> automation.png, dashboard.png, logo.png, Gear-icon.png, noti-bell.png, plug1.png, settings.png, socket1.png, socket2.png
- .env, app.py, automations.json, config.json, temp_log.json

## How the code can be run

- My default directory is /kt272/SmartHomeAppDirectory. Using VSCode i right click on SmartHomeApp and click 'Run in Integrated Terminal'.
- Now that my terminal is in SmartHomeApp, i type 'python app.py' and it runs and launches the webpage.

## Extra Information

- This project was running on my Raspberry Pi 5 running Raspberry OS.
- For the plug registration, A TP-Link account is required through the Tapo app.
- The user should download the entire git repo and run app.py from SmartHomeApp and it should work.
- A requirements.txt file was included in SmartHomeAppDirectory which includes all the libraries that were on my Pi.
- If you want to install all of them (Not all are needed some came with the Pi) then do 'pip install -r requirements.txt' 
 