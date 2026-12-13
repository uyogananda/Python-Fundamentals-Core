departments = {
    "IT": ["A", "B", "C"],
    "HR": ["D", "B"],
    "Sales": ["F", "A"]
}

employes_freq={}

for employess in departments.values():
    for employe in employess:
        employes_freq[employe]=employes_freq.get(employe,0)+1

for employe,count in employes_freq.items():
    if count>1:
        print(employe,"-",count)
print(employes_freq.items)