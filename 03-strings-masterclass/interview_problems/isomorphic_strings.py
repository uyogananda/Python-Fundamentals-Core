def isomorphic(s,t):
    if len(s)!=len(t):
        return False

    mapstot={}
    mapttos={}

    for a,b in zip(s,t):
        if a in mapstot:
            if mapstot[a]!=b:
                return False
        else:
            mapstot[a]=b
        if b in mapttos:
            if mapttos[b]!=a:
                return False
        else:
            mapstot[b]=a

    return True

print(isomorphic("qwe","sdf"))

