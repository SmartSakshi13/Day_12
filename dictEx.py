# Dictionaries sotres key -> value pair

robot = {
	"x" : 2.0,
	"y" : 3.5,
	"theta" : 1.57
}

for key,value in robot.items():
	print(key,value)

# Access and modify

print(f"x : {robot["x"]}")

robot["x"] = 6.6
print(f"After modification : {robot["x"]}")
