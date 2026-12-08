print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


age = int(input('enter your age :'))
if age >= 18:
    print('vote')
    if age > 55:
        print('senior citizen')
    else:
        print('youth citizen')
elif age >= 0:
    print('you cant')
else:
    print('invalid age')
