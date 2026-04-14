import time
from playsound3 import playsound



#Snoozes alarm
def snooze(alarm_hour, alarm_min):

    #If alarm minute goes over 60 it resets to 0
    min = alarm_min + 5
    if alarm_min + 5 >= 60:
        alarm_hour += 1
        alarm_min = min - 60
    else:
        alarm_min += 5
    
    #If alarm hour goes over 24 it resets to 0
    if alarm_hour > 24:
        alarm_hour = 0

    #returns new alarm time
    return alarm_hour,alarm_min



#  GETS CURRENT HOUR AND MINUTE
current = time.localtime()
hour = current[3]
minute = current[4]

#REQUESTS AN ALARM FROM USER
alarm = input("When would you like to wake up?\t")

#SPLITS USER INPUT INTO HOUR AND MINUTE
alarm_hr,alarm_min = [int(x) for x in alarm.split(':')]

while True:
    #CHECKS TIME AND ALARM TIME
    if alarm_hr == hour and alarm_min == minute:
        print("GOOOOD MOOOORNING MORIOOOO!!!")
        #PLAYS SOUND IF THE TIME IS CORRECT
        sound = playsound("C:/[filepath]/MorioChoRadio.mp3",block=False)

        #ASKS IF USER WANTS TO SNOOZE OR TURN OFF THE ALARM
        x = input("Snooze(s) or Off(o)?\t")

        #ADDS 5 MINUTES IF SNOOZED
        if x == 's':
            alarm_hr, alarm_min = snooze(alarm_hr, alarm_min)
            sound.stop()
        elif x == 'o':
            sound.stop()
            break
    
    #UPDATES CURRENT HOUR AND MINUTE
    current = time.localtime()
    hour = current[3]
    minute = current[4]
    
    time.sleep(5)
