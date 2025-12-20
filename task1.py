'''
create a list of 10 sensor readings and remove all values < 0.5
'''

sensor = [0.1,0.9,1.5,6,3.5,0.4,2.1,4.3,1.1,0.3]

print(f"Sensor Reading : {sensor}")
for s in sensor:
	if s < 0.5:
		sensor.remove(s)

print(f" Modified Sensor Readings : {sensor}")


