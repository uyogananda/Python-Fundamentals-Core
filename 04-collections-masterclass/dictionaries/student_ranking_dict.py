students = {
    "Alice": [85, 90, 88],
    "Bob": [70, 75, 72],
    "Charlie": [95, 92, 98],
    "David": [60, 65, 63],
    "Emma": [88, 85, 90],
    "Frank": [78, 80, 76],
    "Grace": [92, 89, 94],
    "Henry": [55, 60, 58],
    "Ivy": [82, 84, 80],
    "Jack": [73, 70, 75]
}

stu_avg={}

for name , marks in students.items():
    stu_avg[name]=sum(marks)//len(marks)

print("Each stu Avg :",stu_avg)


rank_stu=sorted(stu_avg.items(), key=lambda  x:x[1] , reverse=True)

print("Ranking :")
for rank,(name,average) in enumerate(rank_stu ,start=1):
    print(rank ,name,round(average,2))

print("\n Top 3 :")
for student in rank_stu[:3]:
    print(student)
print("\n Bottom 3:")
for student in rank_stu[-3:]:
    print(student)


class_avg=sum(stu_avg.values())/len(stu_avg)
print("Oral Class Avg :",class_avg)


above_avg={name for name,marks in stu_avg.items()
           if marks>=class_avg}

print("\nStu Above Avg",above_avg)


def grade(average):

    if average>90:
        return("A Grade")
    elif average>80:
        return("B Grade")
    elif average>70:
        return("C Grade")
    elif average>60:
        return("D Grade")
    elif average>50:
        return("E Grade")
    elif average>40:
        return("F Grade")
    else:
        return("Fail")


for name,averages in stu_avg.items():
    print(name,"--",round(average,2),"--",grade(averages))