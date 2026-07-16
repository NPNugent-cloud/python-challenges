def calculate_bmi(weight, height):
	bmi = (weight / height **2)
	return bmi

def get_catagory(bmi):
	if bmi <18.5:
		return "Underweight"
	elif bmi <25:
		return "Healthy range"
	elif bmi <30:
		return "Overweight"
	else:
		return "Obese"

def main():

	try:
		height = float(input("Enter your height in m:"))
		weight = float(input("Enter your weight in kg:"))


		bmi = calculate_bmi(weight, height)
		category = get_catagory(bmi)
	
		print(f"Height: {height} m")
		print(f"Weight: {weight} kg")
		print(f"BMI is: {bmi:.1f}")
		print(f"Category: {category}")


	except ValueError:
		print("Please enter numbers only.") 

if __name__ == "__main__":
	main()

