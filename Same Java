public int onlineSolution(int number){
	number = Math.abs(number);
	int max = number % 10;
	int min = number % 10;
	number /= 10;

	while(num > 0) {
		int digit = number % number % 10;

		if(digit > max) {
			max = digit;
		} else if(digit < min) {
			min = digit;
		}

		number /= 10;
	}

	return max - min +1;
}