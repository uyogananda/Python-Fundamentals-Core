emp_info ={"Yoga":20000,
           "Nanda":20000,
           "Hari":37000,
           "Nari":45000,
           "Akash":17000}

high_s=max(emp_info,key=emp_info.get)
low_s=min(emp_info,key=emp_info.get)

total=0
unique_s=[]
dup_s=[]
freq={}
for emp,salary in emp_info.items():
    total+=salary
    freq[salary]=freq.get(salary,0)+1
print(freq)

for salary in freq:
    if freq[salary]==1:
        if freq[salary] not in unique_s:
            unique_s.append(salary)
    else:
            dup_s.append(salary)
avg=total//len(emp_info)

print("Highest salary :",high_s,emp_info[high_s])
print("Lowest salary :",low_s,emp_info[low_s])
print("Average salary :",avg)
print("Unique salary :",unique_s)
print("Duplicate salary :",dup_s)







