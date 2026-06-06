public class Main{

	public static void jarcount(int tub, int sixoz, int twooz, int min2, int min6){
		int twoOzCount = 0;
		int sixOzCount = 0;

		//If 2oz min has been set
		if(min2 != 0){
			tub -= min2*twooz;
			twoOzCount = min2;
		}

		//If 6oz min has been set
		if(min6 != 0){
			tub -= min6*sixoz;
			sixOzCount = min6;
		}
		System.out.println(sixOzCount)
;		int[][] output = new int[tub/sixoz][3];
		int remainder = 0;
		int deminishingVolume = tub/sixoz;

		for(int i = 0; i<(deminishingVolume); i++){
			sixOzCount++;
			tub-=sixoz;
			remainder = tub%twooz;
			output[i] = new int[]{sixOzCount, twoOzCount+(tub/twooz), remainder};
		}

		for(int[] row:output){
			System.out.println("6oz: "+row[0]+" 2oz: "+row[1]+" Remaining: "+row[2]+"g.");
		}


	}

	public static void main(String[] args){
		int min2, min6;
		if (args.length > 2) {
			//Check if minimum 2oz was input
			try{
				min2 = Integer.parseInt(args[3]);
			}
			catch(Exception e){
				min2 = 0;
			}
			//Check if minimum 6oz was input
			try{
				min6 = Integer.parseInt(args[4]);
			}
			catch(Exception e){
				min6 = 0;
			}

			jarcount(Integer.parseInt(args[0]), Integer.parseInt(args[1]), Integer.parseInt(args[2]), min2, min6);
		}
		else{
			System.out.println("Invalid input; please try again.");
		}
	}
}