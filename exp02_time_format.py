print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


time = input('enter the time HH:MM :')
hour = int(time[:2])     
minute = int(time[3:])    

if hour < 0 or hour > 24 or minute < 0 or minute > 59 or (hour == 24 and minute != 0):
    print('invalid time !')
else:
    period = 'AM' if hour < 12 or hour == 24 else 'PM'
    hour12 = hour % 12
    if hour12 == 0:
        hour12 = 12
    print(f'{hour12}:{minute:02d} {period}')
