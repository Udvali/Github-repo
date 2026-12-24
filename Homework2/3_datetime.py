import datetime as dt

#2024/12/15 date string into datetime
given_date='2024/12/15'
date = dt.date.strptime(given_date,'%Y/%m/%d') 
print(date)
print(type(date)) 

a=dt.date(2024,12,15)
print(a)
print(type(a))

#add 7 days to the date
new_date = date + dt.timedelta(days=7)
print(f'added 7 days: {new_date}')

#transform it to 'December 22, 2024' format
new_format = new_date.strftime('%B %d, %Y')
print(f'formatted date: {new_format}')


print(dt.datetime.fromtimestamp(dt.datetime.today().timestamp()))

