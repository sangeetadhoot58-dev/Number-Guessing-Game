import random
while True:
	computer_no = random.randint (1,100)
	#print(computer_no**2)
	
	count = 1
	n = int(input("guess computer number:"))
	while n!= computer_no:
		count+=1
		if n > computer_no:
			print("lower")
		else :
			print("higher")
		n = int(input("guess  computer number:"))
		
	print(" ")	
	print("correct")
	print(" ")
	print("total guess =",count)
	print(" ")
	print("- --- - New Game - --- -")
	print(" ")
	
