a = []
print(a)
a = [1, 2, 3, 18]
print(a)
a = [-7.1, None, ["Bob", "Jane"], True, 1000]
print(a)
print(len(a))

print(a[2])
a[2] = "Now I changed the list!"
print(a)
print(a[::-1])
#slice to only get: None, True
print(a[1::2])
print(a[2::-2])
print(a[::-1][2::2])

a1 = [1,2,3]
a2 = [4, 5, 6]
print(a1 + a2*3 + a1)
a = (a2 + a1 + a2)
a.sort()
print(a)

a = [1,2,3]
a.append(67) # adds 1 item in the end
print(a)
b = ["Bob"] * 4
a.extend(b) # adds one list to the end, same as a + b
print(a)

# pop removes by position
x = a.pop(3)
print(x)
print(a)

a.remove(3)
print(a)
while True:
    try:
        a.remove("Bob")
    except ValueError:
        break
print(a)



