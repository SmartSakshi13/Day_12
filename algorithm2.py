# Algorithm Thinking

# e.g count occurance

data = [1,2,3,4,5,2,2,3]
count = {}
for x in data:
	count[x] = count.get(x,0)+1

print(count)
