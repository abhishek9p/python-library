print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


menu = {
    '1': ('Pizza', 150),
    '2': ('Burger', 80),
    '3': ('Sandwich', 60),
    '4': ('Coffee', 40)
}
bill = 0
while True:
    print('\n----- FOOD MENU -----')
    for key, (item, price) in menu.items():
        print(f'{key}. {item} - Rs {price}')
    print('0. Exit and show bill')

    choice = input('enter your choice :')
    if choice == '0':
        break
    elif choice in menu:
        item, price = menu[choice]
        qty = int(input('enter quantity :'))
        if qty > 0:
            bill = bill + price * qty
            print(f'{qty} x {item} added')
        else:
            print('invalid quantity')
    else:
        print('invalid choice')

print(f'total bill : Rs {bill}')
