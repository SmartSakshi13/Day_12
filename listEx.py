# a list stores multiple items in order

number = [10,20,30,40]
print(f"List : {number}")
print(f"Oth element {number[0]}")

number[1] = 25
print(f"List After Modification : {number}")

number.append(50)
number.insert(1,70)
print(f"After append(50) and insert(1,70) : {number}")

number.remove(30)
number.pop()
del number[0]

print("List after remove(30) , pop() and del")
for n in number:
	print(n)
