# Algorithm Thinking 

# e.g Find Max Value

a = [1,2,32,7,0,6]
maxVal = a[0]
for x in a:
	if x > maxVal:
		maxVal = x

print("List:",a)
print(f"Max Value : {maxVal}")
