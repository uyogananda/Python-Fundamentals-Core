from datetime import date

day=int(input("Enter Date :"))
month=int(input("Enter Month :"))
year=int(input("Enter year :"))

birthyear = date(year,month,day)
today=date.today()

age=today.year-birthyear.year

if (today.month or today.day)<(birthyear.month or birthyear.day):
    age-=1

print("Age :",age)
