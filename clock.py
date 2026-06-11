import time
t = time.strftime('%H:%M:%S')
print(t)
hour=int(time.strftime('%H'))
print(hour)
if hour < 12:
    print("good morning")
elif hour < 16:
    print("good afternoon")
else:
    print("good night") 

timestamp = time.strftime('%M')
print(timestamp)
timestamp = time.strftime('%S')
print(timestamp)


 