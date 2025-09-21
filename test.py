x = 'Header: key1=value1; key2=value2; key3=value3'
x = x.split(':')
list_add = []

print(x)

y = x[1].split(';')

print(y)

for element in y:
    q = element.strip(': ')
    q = q.split("=")
    list_add.append(q)

print(list_add)
