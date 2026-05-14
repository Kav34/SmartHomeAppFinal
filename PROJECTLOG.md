# Project Log


## Week 1 [w/c 05/01/2026]

**Focus:** All Hardware Delivered + Setting Up + Environment Configuration 

- Finished Setup of Raspberry Pi and set up ssh connection with laptop
- Fixed errors with connections and created initial files 

---

## Week 2 [w/c 12/01/2026]

**Focus:** Version Control + Web App Development + Setting up PIR Sensor

- Updated git with all my updates 
- Which included python code where if motion was detected from the sensor it will send an email which is currently in testing
- Also code was added to detect motion from a gpio pin / sensor. This is trial code as i setup the web interface and code together for interview

---

## Week 3 [w/c 19/01/2026]

**Focus:** Email Notification System and Web Development

- Fixed error: Fixed the error where emails weren't sending due to gmail security of third party apps accessing emails by using an app password rather than a manual login.
- A manual login is being used for now to test the code and get the main part working.
- Added emails that send and recieve emails that motion has been detected.
- This only worked when i ran the code in the terminal, so i created a service which allows the program to run when the pi is rebooted. 
- This allows the program to send emails without having me run the program every time.
- However, i need to finish off the web and implement a timer so that the users inbox doesn't get filled with emails.

---

## Week 4 [w/c 26/01/2026]

**Focus:** Web Interface Development and E-Mail Notification Timer

- Still developing the webpage to display the camera feed and also fixing issues with kasa plug connectivity
- I managed to implement a timer into my sensor code so that it doesn't spam the users inbox with emails
- Was very ill this week so not much completed as I wanted so running a tiny bit behind but I managed to develop the webpage and finish the camera feature when motion is detected.
- However I still need to work on the way the camera captures when motion is detected as its not 100% the right way so will fix more next week.
- Next week i will also focus on the read me and clean up the project log to log my activity much better.

---

## Week 5 [w/c 02/02/2026]

**Focus:** Demo Preparation and Issue Tracking

- Im still very ill this week which meant i couldn't do as much as i wanted before the demo.
- Developing this i sometimes got stuck on what features to add and what to focus on and get stuck on developing features.
- This meant i wasted time so i decided to break down my problem into smaller problems / issues.
- As seen on the gitlab issue board i moved some issues which ive started and working on to their respective tabs while other final features are in the open. Some of the features are meant to be shown in the demo while others are meant for later once my system is at a stable point.
- Finishing up on developing a the webapp with a Clean Smart hope app ui and some api calls that i will finish off after the demo.
- For the demo i wanted to showcase just the basic features - Gain feedback and hopefully finish off and cleanup after.

---

## Week 6 [w/c 09/02/2026]

**Focus:** Preparing for Demo/Interview and Post Interview Notes

- Feeling better - Interview this week
- This week i committed all the updates to my gitlab repo to prepare for the interview. I managed to complete all the features i wanted to showcase in the interview, however for my personal deadline and the work i agreed with my supervisor i should of developed another feature (Smart Plug).
- POST INTERVIEW: The interview in my opinion went okay. I managed to present my presentation which i prepared, which showcases all the work i've done so far, what i plan to do in the future and what kind of hardware im using. The presentation part went very well with me being able to answer majority of the questions. However, i did run into an issue with running the code. I normally run the code using SSH from my laptop using my monitor however i did not have a way to connect my pi to the internet to do SSH. 
- Taking this feedback and mistake for the viva i will figure out a way to run my code with this being a screen or connecting the pi directly to my laptop. 
- As i wasnt able to directly show my code running, i took videos/showcases of me running my system to show to the marker which she seemed to like. I also walked her through my code explaining everything and answering any questions.
- In the next couple of weeks i will be developing more on top of features i have and creating new ones and integrating them all together. As it is reading week next week i will try do some work.

---

## Week 7 [w/c 16/02/2026]

**Focus:** Research and Reflecting from Demo (Reading Week)

- Unexpected: Reading week was this week but i had to go back home this week and was unable to do much work and couldnt bring my hardware to develop more features.
- I did find more resources to help me develop certain features such as my plug and getting a temp sensor to display data. 
- I just need to find a way to display this data onto my webapp.

---

## Week 8 [w/c 23/02/2026]

**Focus:** Research Python Kasa plug repo + Find how to integrate

- Updated sensor code with new password.
- Creating the kasa smart plug code independently and testing to see if i can turn it on and off.
- Tried to integrate it into my project which ill do this or next week.

---

## Week 9 [w/c 02/03/2026]

**Focus:** Start Dissertation (Introduction + Aims and Objectives)

- Started Dissertation, however i need to develop more so i have more for my write up - Focus on abstract and my literature review
- ADD MORE COMMENTS

---

## Week 10 [w/c 09/03/2026]

**Focus:** Tapo Smart plug endpoint development

- My progress is falling a bit behind the planned schedule but im sure that the majority of the features will be developed within the following weeks.
- I also want to meet with my supervisor to discuss dissertations and showcase majority of the features of my project and recieve feedback. This will happen next week.
- Ive done some work this week to catchup, Setting up my plug and creating endpoints to get the status, turn on and off the plug.

- **Issue:** However, following a firmware update applied to the plug on sunday, the python-kasa library was not compatible meaning that the smart plug control no longer works. This issue was solved by getting an identical plug with older firmware.

- **Risk:** This is a major issue as an automatic firmware update could happen and the issue may come back. This will be documented as a known limitation in my dissertation.
---

## Week 11 [w/c 16/03/2026]

**Focus:** Tapo plug web integration and Planning for DHT11 Sensor

- This weekend i was back home, so connecting to my network was a lot easier than my accommodations wifi which led me to find solutions that i will need to use for my viva.
- I looked at mobile hotspots, laptop hotspots, etc., but im currently developing on my normal wifi and ill showcase on my hotspot most likely due to issues with my laptop hotspot and connecting the kasa plug.
- Im also integrating the kasa plug feature into my webpage by assigning the endpoints to buttons and allowing the user to control the plug
- I also plan on adding a feature that allows multiple plugs to be connected, and if possible allow the user to discover plugs and choose the plugs.
- I also plan on a section that displays the data of my temperature sensor.
- I wrote a sample program that shows my sensor working, so now i just need to get the data onto my dashboard.
- Next week i plan on building my automation if, i get the plugs working as intended unless i run into wifi/data issues.
- Meeting with supervisor this week to discuss progress.

---

## Week 12 [w/c 23/03/2026]

**Focus:** DHT11 Sensor Hardware installation

- Fixed new Temperature sensor (DHT11) to my raspberry pi via the raspberry pi GPIO pins

---

## Week 13 [w/c 30/03/2026]

**Focus:** DHT11 sensor data display (Library installation)

- Fixed new Temperature sensor (DHT11) to my raspberry pi via the raspberry pi GPIO pins
- Wrote test code to get the temp sensor data displayed on the terminal and webpage 
- Started working on the UI changes for DHT11 sensor to display on dashboard

---

## Week 14 [w/c 06/04/2026]

**Focus:** Dashboard UI update and DHT11 backend integration

- Finish updating UI for DHT11 sensor to display as a information box on the dashboard
- Added Flask backend for DHT11 sensor to read and display the data to the frontend via routes and logic
- Did Not update so added JavaScript to allow the frontend webpage to update the DHT11 Sensor values every 5 seconds with a timer of last update
- Fixed and Updated Dashboard NavBar with routes and matching UI
- Plan on updating Project Log to look more readable and clean up unnecessary information and replace with new categories

**To Do:** Work on integrating automation engine with webpage

---

## Week 15 [w/c 13/04/2026]

- Updated Automation page with Rows to display created Automations
- Added Delete Automations + Toggle and Load Automation Functionality
- Added CSS Styling to Automation Page + Automation UI Card + Matched Layout with E-Home Theme
- Had a meeting with my supervisor to showcase progress and discuss dissertation and viva.
- Reflected on progress made, said the automation system was what he was looking for and suggested additional features that i could add.
- I will schedule another meeting to discuss dissertation Progress

- Added Settings Page and Configuration JSON file (Stores user information that they can change)
- Added Schedule logic to automation engine - Reflecting on suggestions from my supervisor 
- Schedular allows user to choose when to turn on or off the plug.

- Updated Automation Page UI to now show the schedule options

---

## Week 16 [w/c 20/04/2026]

**Focus:** Final Touches on Dissertation and Complete it + Final Touches Up On Code + Documentation

- Set up and had a meeting with my supervisor to discuss my dissertation and an final overlook of my system
- Gave me some advice that I used to update my dissertation and system such as headings.
- Conducted and Finished Non-/Functional and Integration Testing of the system this week and displayed test results in the dissertation appendix

## Week 17 [w/c 27/04/2026]

**Focus:** Submission of Software System and Dissertation

- Submitted Dissertation to Blackboard
- Updated GitLab with necessary updates such as comments and updated Readme.md


## Week 19 [w/c 11/05/2026]

**Focus:** Presentation review and preparation for the final viva

- Set up and had a meeting with my supervisor to discuss my presentation and more information about the viva
- Practiced the overall flow of the viva and prepared myself for questions.