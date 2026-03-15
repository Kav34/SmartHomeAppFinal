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

## Week 6 [w/c 09/02/2026]

- Feeling better - Interview this week
- This week i committed all the updates to my gitlab repo to prepare for the interview. I managed to complete all the features i wanted to showcase in the interview, however for my personal deadline and the work i agreed with my supervisor i should of developed another feature (Smart Plug).
- POST INTERVIEW: The interview in my opinion went okay. I managed to present my presentation which i prepared, which showcases all the work i've done so far, what i plan to do in the future and what kind of hardware im using. The presentation part went very well with me being able to answer majority of the questions. However, i did run into an issue with running the code. I normally run the code using SSH from my laptop using my monitor however i did not have a way to connect my pi to the internet to do SSH. 
- Taking this feedback and mistake for the viva i will figure out a way to run my code with this being a screen or connecting the pi directly to my laptop. 
- As i wasnt able to directly show my code running, i took videos/showcases of me running my system to show to the marker which she seemed to like. I also walked her through my code explaining everything and answering any questions.
- In the next couple of weeks i will be developing more on top of features i have and creating new ones and integrating them all together. As it is reading week next week i will try do some work.

## Week 7 [w/c 16/02/2026]

- Unexpected: Reading week was this week but i had to go back home this week and was unable to do much work and couldnt bring my hardware to develop more features.
- I did find more resources to help me develop certain features such as my plug and getting a temp sensor to display data. 
- I just need to find a way to display this data onto my webapp.

## Week 8 [w/c 23/02/2026]

- Updated sensor code with new password.
- Creating the kasa smart plug code independently and testing to see if i can turn it on and off.
- Tried to integrate it into my project which ill do this or next week.

## Week 9 [w/c 02/02/2026]

- Started Dissertation, however i need to develop more so i have more for my write up - Focus on abstract and my literature review
- ADD MORE COMMENTS

## Week 10 [w/c 09/02/2026]

- Im falling a bit behind compared to my plan schedule mentioned in my report, however i now an confindent ill be able to catchup and complete majority of the features by this week or next week.
- I also want to meet with my supervisor to discuss dissertations and showcase majority of the features of my project and recieve feedback. This will happen next week.