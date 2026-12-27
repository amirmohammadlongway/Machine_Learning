import help
users=help.users_reveals()
while True:
    while True:
        try:
            name=input('Enter your name:').strip()
            if len(name)<3:
                raise ValueError
            if not name.isalpha():
                raise TypeError
        except ValueError:
            print('name should be more than 2 charactors!')
        except TypeError:
            print('Dont use numbers!')
        else:
            break
    while True:
            try:
                fname=input('Enter your family_name:').strip()
                if len(name)<3:
                    raise ValueError
                if not name.isalpha():
                    raise TypeError
            except ValueError:
                print('name should be more than 2 charactors!')
            except TypeError:
                print('Dont use numbers!')
            else:
                break
    user_name=name+fname
    if user_name not in users.keys():
        sign_q=int(input('You are not defined in our dealership\nDo you want to sign in?(1.yes or 2.no):'))
        match sign_q:
            case 2:
                break
            case 1:
                print(help.add_user(name,fname))
                break
    else:
        while True:
            while True:
                try:
                    password=int(input('Enter your password:'))
                    if not password.is_integer():
                        raise TypeError
                    if password<1000 or password>9999:
                        raise ValueError
                except TypeError:
                    print('please use numbers!')
                except ValueError:
                    print('password should contains 4 digits')
                else :
                    break
            if password==users[user_name][1]:
                print(f'welcome {name}')
                break
            else:
                print('incorrect password!')
        break
while True:
    menu=int(input('1.SALES\n2.DEAL\n3.CAR VALUATION\nEnter a number:'))
    match menu:
        case 1:
            pass
        case 2:
            print('This section is unavailable now!')
        case 3:

            name=input('Car_name:')
            year=int(input('Car_model:'))
            mile=int(input('Mileage:'))
            tran=input('transmission:')
            print(help.predict(name,year,mile,tran))