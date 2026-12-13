n=int(input("Enter marks: "))
studentinfo = {
    "name" : "Sdname",    
    "marks" : n
                          } 

if studentinfo["marks"]>=90 :
    print("A grade")
elif studentinfo["marks"]>80 :
    print("B grade")
elif studentinfo["marks"]>60:
    print("C grade")
else :
    print("fail")