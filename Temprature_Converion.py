temprature = float(input("Enter your temprature;"))
option = input("Choose Temprature: Celcius or Farnheit (C/F)")

if option == "Celcius" or "C" or "c" :
        temprature = (temprature-32) * 5/9
        print("The tempraure in Celcius is:",temprature,"C")
elif option == "Farnheit" or "F" or "f" :
    temprature = (temprature*9/5) +32

    print("The temprature in Farnheit is:",temprature,"F") 
    

