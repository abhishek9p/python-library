print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


def add(*values, sign=1):
    total = 0
    for a in values:
        total = total + a
    return total * sign

print(add(10, 20, 30, 40, 50, 60, 70, sign=-1))

def error_log(first, *args):
    print(f'[{first}] :', *args)

error_log('info', 'user login', 'wrong ip')
error_log('error', 'no database found', 'check records')

def show_details(**kwargs):
    for key, value in kwargs.items():
        print(f'{key} : {value}')

show_details(name='avijeet', id=101, dept='CSE')
