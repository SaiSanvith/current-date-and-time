import random
import time
def getRandomDate(starDate,endDate):
    print("printing random date between ",starDate," and ",endDate)
    Dateformat='%m/%d/%y'
    startTime = time.mktime(time.strptime(starDate, Dateformat))
    endTime = time.mktime(time.strptime(endDate, Dateformat))
    randomTime = random.randint(startTime, endTime)
    return getRandomDate

print("random Date is ",getRandomDate("1/1/2020","12/31/2020"))