#0-100 hoorondoh too hewleh
#with while loop
x=0
while x<101:    #or <=100
    print(f"Current number is {x} (while loop)")
    x += 1

#0-100 hoorondoh too hewleh
#with for loop
for x in range(100):
    print(f"Current number is {x} (for loop)")

#0-100 hoorondoh too hewleh
#first create a list and then with for loop
mylist=[1,2]
while len(mylist)<100:
    mylist.append(len(mylist)+1)
print(mylist)
for x in mylist:
    print(f"Current number is {x} (list and for loop)")

#Zuwhun 5d huwagddag too hewleh
x=0
while x<101:
    if x%5==0:
        print(f"This number can be divided by 5 without remainder: {x}")
    x += 1