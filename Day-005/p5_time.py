import time
hour = time.strftime('%H:%M:%S')
hour =int(input("Enter hour:"))
print(hour)

if (hour>=0 and hour<12):
    print("GM Sir")
elif(hour>=12 and hour<17):
    print("GF Sir")
if(hour>-17 and hour<0):
    print("GN Sir")

