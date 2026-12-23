import csv
from collections import Counter

names=[]
salary=[]
department=[]

with open("employes.csv","r") as file:
    content=csv.DictReader(file)
    for row in content:
            name=(row["name"])
            names.append(name)
            salari=int(row["salary"])
            salary.append(salari)
            depart=(row["department"])
            department.append(depart)
count=Counter(department)
print("Total Employes :",len(names))
print("Average Salary :",sum(salary)/len(salary))
print("Hihest Salaary :",max(salary))
print("Lowest Salary :",min(salary))
for num,department in count.items():    
    print(num,":",department)


