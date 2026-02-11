# Project Log


## Week 1 [w/c 05/01/2026]

- Finished Setup of Raspberry Pi and set up ssh connection with laptop
- Fixed errors with connections and created initial files 

## Week 2 [w/c 12/01/2026]

- Updated git with all my updates 
- Which included python code where if motion was detected from the sensor it will send an email which is currently in testing
- Also code was added to detect motion from a gpio pin / sensor. This is trial code as i setup the web interface and code together for interview

## Week 3 [w/c 19/01/2026]

- Fixed error: Fixed the error where emails weren't sending due to gmail security of third party apps accessing emails by using an app password rather than a manual login.
- A manual login is being used for now to test the code and get the main part working.
- Added emails that send and recieve emails that motion has been detected.
- This only worked when i ran the code in the terminal, so i created a service which allows the program to run when the pi is rebooted. 
- This allows the program to send emails without having me run the program everytime.
- However, i need to finish off the web and also implement a timer so that the users inbox doesnt get filled with emails.

## Week 4 [w/c 26/01/2026]

- Still developing the webpage to display the camera feed and also fixing issues with kasa plug connectivity
- I managed to implement a timer into my sensor code so that it doesnt spam the users inbox with emails
- Was very ill this week so not much completed as i wanted so running a tiny bit behind but i managed to develop the webpage and finish the camera feature when motion is detected.
- However i still need to work on the way the camera captures when motion is detected as its not 100% the right way so will fix more next week.
- Next week i will also focus on the read me and clean up the project log to log my activity much better.

## Week 5 [w/c 02/02/2026]

- Im still very ill this week which meant i couldnt do as much as i wanted before the demo.
- Developing this i sometimes got stuck on what features to add and what to focus on and get stuck on developing features.
- This meant i wasted time so i decided to break down my problem into smaller problems / issues.
- As seen on the gitlab issue board i moved some issues which ive started and working on to their respective tabs while other final features are in the open. Some of the features are meant to be shown in the demo while others are meant for later once my system is at a stable point.
- Finishing up on developing a the webapp with a Clean Smart hope app ui and some api calls that i will finish off after the demo.
- For the demo i wanted to showcase just the basic features - Gain feedback and hopfully finish off and cleanup after.