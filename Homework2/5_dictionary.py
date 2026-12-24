#negen hunii ner, nas, huis, tsalin, tursun on sar udur buhii dictionary uusgene

a_dict = {'Name': 'Oyun', 'Age': 25, 'Sex': 'F', 'Salary': 5000000, 'BirthData': '01.01.1990'}

#dahin nemj 4 hun deer uusgene

b_dict = {'Name': 'Bat', 'Age': 30, 'Sex': 'M', 'Salary': 6000000, 'BirthData': '01.12.1980'}
c_dict = {'Name': 'Dorj', 'Age': 48, 'Sex': 'M', 'Salary': 3000000, 'BirthData': '31.01.1975'}
d_dict = {'Name': 'Tsetseg', 'Age': 50, 'Sex': 'F', 'Salary': 9000000, 'BirthData': '11.6.1970'}
e_dict = {'Name': 'Bayar', 'Age': 35, 'Sex': 'M', 'Salary': 1000000, 'BirthData': '01.01.1989'}

#pandas Dataframe uusgene

import pandas as pd

df = pd.DataFrame([a_dict, b_dict, c_dict, d_dict, e_dict])
print(df)