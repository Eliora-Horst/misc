print("sigma:",1+2+37+74)


import math 
counter = 0
for i in range(74):
	if math.gcd(i, 74)==1:
		counter += 1
print(counter)