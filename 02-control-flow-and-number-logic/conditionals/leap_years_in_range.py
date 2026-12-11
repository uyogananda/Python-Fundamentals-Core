start = int(input("Enter start: "))
end = int(input("Enter end: "))

for year in range(start, end + 1):
        if (year%4==0 and year%100!=0) or year%400==0:
            print(year, end=" ")