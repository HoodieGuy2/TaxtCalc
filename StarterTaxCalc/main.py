import json
import os


# This function is used to display the menu
def Menu():
  # Initialize screen
  os.system('clear')

  # DEPRICATED METHOD, CURRENT RATE IS NOT USED IN THIS VERSION
  #region

  _taxRate = float(0.00)

  # Load tax rate from file
  with open("data.json", "r") as file:
    data = json.load(file)  # Load the data from the file
    _taxRate = data["taxRate"]  # Set current rate to the rate in the file

  #endregion

  # Display the menu
  print("//Tax Calculator//")
  print("1. Calculate Price")
  print("2. Change Tax Rate")
  print("3. Exit")

  # Get the user's choice
  choice = int(input("Enter your choice: "))

  # Check if the choice is valid
  match choice:
    case 1:
      CalculatePrice(_taxRate)
    case 2:
      Init()
    case 3:
      os.system('clear')
      print("Goodbye!")
      exit()
      # If the choice is invalid, display an error message
    case _:
      os.system('clear')
      print("Invalid choice")
      Menu()


# This function is used to initialize the program
# It asks the user for the tax rate and then calls the menu function
def Init():
  # Initialize screen
  os.system('clear')
  global _taxRate

  # Get the tax rate from the user
  _taxRate = float(input("Enter tax rate: "))

  # Check if the rate is valid
  CheckRepairRate(_taxRate)

  Menu()


# This function is used to check if the rate is non-zero and if the user wants to change it
def RateReading(currentRate):
  #if there is no rate set, initialize the program
  if (currentRate == 0):
    Init()
  # Otherwise, ask if the user wants to change the rate
  elif (input("Would you like to change the tax rate? (y/n) ").lower() == "y"):
    Init()
  # When the user doesn't want to change the rate, calculate the price
  else:
    currentRate = CheckRepairRate(currentRate)

    CalculatePrice(currentRate)


# This function is used to calculate the price based on the tax rate
def CalculatePrice(rate):
  # Initialize screen
  os.system('clear')

  # Check if the rate is valid
  if (rate == float(0.00)):
    print("Tax rate is invalid / not set. Please set the tax rate first.")
    input("Press enter to continue...")
    Menu()

  # If the rate is valid, ask the user for the price
  print("Enter price to calculate tax: ")

  # Get the price from the user
  price = float(input())

  # Check if the price is negative
  if (price < 0):
    os.system('clear')
    print("Price cannot be negative")
    CalculatePrice(rate)
  # Otherwise, calculate the tax and display the total
  else:
    print("Price: " + str(price))

    # Calculate the tax and round it to 2 decimal places
    _taxTotal = (round(CalculateTax(price) * 100)) / 100
    print("Tax Total: " + str(_taxTotal))

    print("Total: " + str(price + CalculateTax(price)))

  # Ask if the user wants to calculate another price
  if (input("Would you like to calculate another price? (y/n) ").lower() == "y"
      ):
    CalculatePrice(rate)
  else:
    Menu()


# /// UTILITY FUNCTIONS /// #


# This function is used to calculate the tax based on the price and rate
def CalculateTax(price, rate=0.05):

  # Load the rate from the file
  with open("data.json", "r") as file:
    data = json.load(file)
    rate = data["taxRate"]

  # Calculate the tax
  return price * rate


# This function is used to check if the rate is valid
def CheckRepairRate(rate):

  # Check if the rate is negative
  if (rate < 0):
    rate *= -1

  # Check if the rate is greater than 1
  if (rate > 1):
    rate = rate / 100

  # Save the rate to the file
  data = {"taxRate": rate}
  with open("data.json", "w") as file:
    json.dump(data, file, indent=4)

  # Display the rate
  print("Tax rate is set to " + str(rate))
  input("Press enter to continue...")

  # Return the rate
  return rate


# Start the program
Menu()
