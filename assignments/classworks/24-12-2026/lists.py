l = list()

l.append(1)
l.append(2)
l.append(3)
l.append(4)
l.append(5)

print(l)

l.append("Hello")

print(l)

print(len(l))

l2 = list([1,2,3,4,5])
print(l2)

# квадратні дужки дозволяють дістати один із елементів по індексу. Підтримує негативні індекси.

print(l[-1])
print(l[-2])

# silce [start:]
print(l[-1])
print(l[-2])

# silce [start:stop:step]

print(l[1::2])

# reverse
print(l[::-1])

l2.reverse()
print(l2)

l.extend("world")
print(l)

print(l2)
print(l2.pop(4))
print(l2)

l.insert(2, "Hello")

l_copy = l
l.clear()

print(l_copy)