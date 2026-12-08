print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


class Battery:
    def __init__(self, mah, level=100):
        self.mah = mah
        self.level = level

    def check(self):
        if self.level <= 20:
            return 'LOW BATTERY Replace'
        return 'FINE'

    def __str__(self):
        return f'Battery : {self.mah} | level : {self.level}'

class Mobile:
    def __init__(self, model, mah=5000):
        self.model = model
        self.battery = Battery(mah)    

    def drain(self, d=15):
        self.battery.level = max(self.battery.level - d, 0)

    def boost(self, b=10):
        self.battery.level = min(self.battery.level + b, 100)

    def __str__(self):
        return f'Model -> {self.model} and battery -> {self.battery}'

phone = Mobile('Iphone 15', 3450)
print(phone, ' | ', phone.battery.check())
phone.drain(85)
print(phone, ' | ', phone.battery.check())
phone.boost()
print(phone, ' | ', phone.battery.check())
