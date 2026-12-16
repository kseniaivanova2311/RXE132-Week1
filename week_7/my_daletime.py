import datetime

now = datetime.datetime.now()

print(now.year) #kuvab praeguse aasta (2026)
print(now.month) #kuvab praeguse kuu (1-12)
print(now.day) #kuvab praeguse päeva (1-31)
print(now.hour) #kuvab praeguse tunni (0-23)

weekday = now.strftime("%a")
print(weekday)