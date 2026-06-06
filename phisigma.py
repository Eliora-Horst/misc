#The phi function calculates the number of integers k in the range 1 ≤ k ≤ n for which the greatest common divisor gcd(n, k) is equal to 1 [i.e. relatively prime]. The integers k of this form are sometimes referred to as totatives of n. 
##Example: φ(9) = [1, 2, 4, 5, 7, 8] = 6

#The sigma function, denoted as σ(n), calculates the sum of all positive divisors of a given integer n. For example, σ(12) = 1 + 2 + 3 + 4 + 6 + 12 = 28. The sigma function is also known as the sum-of-divisors function
##Example: σ(9) = 1 + 3 + 9 = 13

# φ(74) = φ(σ(74))

import math 

def phi(num):
	counter = 0
	for i in range(num):
		if math.gcd(i, num)==1:
			counter += 1
	return counter;

def sigma(num):
	total = 0
	for i in range(1, num+1):
		if num%i == 0:
			total += i
	return total

def phi_phisigma(num):
	if phi(num)==phi(sigma(num)):
		return (True)
	else:
		return(False)

import sys, getopt
argumentList = sys.argv[1:]
options = "crv:"
verbose_options = ["Check", "Range", "Verbose"]

try:
	arguments, values = getopt.getopt(argumentList, options, verbose_options)
	for currentArgument, currentValue in arguments:
		if currentArgument in ("-c", "--Check"):
			num = sys.argv[2]
			print(phi_phisigma(int(num)))

		# elif(currentArgument in ("-r", "--Range")):
		# 	num = int(currentValue)
		# 	for i in range(num):
		# 		if phi_phisigma(i):
		# 			print(i)

		elif(currentArgument in ("-v", "--Verbose")):
			num = int(currentValue)
			for i in range(num):
				if phi_phisigma(i):
					print(i,"The φ and φ(σ) values are both ",phi(i))

except getopt.error as err:
	print(str(err))