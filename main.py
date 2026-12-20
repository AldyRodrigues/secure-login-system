from auth import register, login

while True:
    r=int(input('1-Register user.\n'
          '2-Login.\n'
          '3-Exit program.\n'))
    if r == 1:
        register()
    elif r == 2:
        login()
    else:
        break