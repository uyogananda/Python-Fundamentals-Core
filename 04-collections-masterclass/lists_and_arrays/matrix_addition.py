a = [ [1,2,3],
      [4,5,6]]
b =[[4,5,6],
    [2,3,4],
    [1,2,3]]

result = [[0,0,0],
          [0,0,0],
          ]

for i in range(2):
    for j in range(3):
        for k in range(3):
            result[i][j]+=a[i][k]*b[k][j]
for row in result:
    print(row)