def flatten(lst):
    result =[]
    for items in lst:
        if isinstance(items,list):
            result.extend(flatten(items))
        else:
            result.append(items)
    return result


value  =[[1,2],[2,4],[5,6],[7,0]]
flat = flatten(value)
print("Flatten :",flat)