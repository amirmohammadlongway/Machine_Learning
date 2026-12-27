def users_reveals():
    res={}
    with open('users.txt') as file:
        whole=file.readlines()
    for user in whole:
        if user!='\n':
            user=user.split('>>')
        res[user[0]]=[int(user[1]),int(user[2].split('\n')[0])]
    return res
def add_user(name,fname):
    import random
    with open('users.txt') as file:
        users=file.readlines()
    IDS=[]
    passwords=[]
    for user in users:
        if user!='\n':
            user=user.split('>>')
        IDS.append(int(user[1]))
        passwords.append(int(user[2].split('\n')[0]))
    while True:
        ID=random.randint(10000,99999)
        if ID not in IDS:
            break
    while True:
        password=random.randint(1000,9999)
        if password not in passwords:
            break
    with open('users.txt','a') as file:
        file.write(f'{name+fname}>>{ID}>>{password}\n')
    res=f'Congrats!\nYou are added to dealer ship\nID:{ID} & password:{password}'
    return res
import pandas as pd
import joblib
model=joblib.load('car_model.pkl')
le=joblib.load('car_encoder.pkl')
columns=joblib.load('columns.pkl')
def predict(name,year,mile,transmission):
    car_code=le.transform([name])[0]
    new_car=pd.DataFrame({'Car_name':[car_code],'Year':[year],'mileage':[mile],'Transmission':[transmission]})
    new_car=pd.get_dummies(new_car,drop_first=True)
    new_car=new_car.reindex(columns=columns,fill_value=0)
    res=model.predict(new_car)
    return res