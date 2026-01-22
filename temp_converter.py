import sys

def cel_to_far(c):
    return (c* 9/5) + 32

def cel_to_kel(c):
    return c + 273.15

def far_to_cel(f):
    return (f-32)* 5/9

def far_to_kel(f):
    return (f-32)* 5/9 + 273.15

def kel_to_cel(k):
    return k-273.15

def kel_to_far(k):
    return (k-273.15)*9/5 +32

def main():
    while True:
        print("/n Temperature Converter")
        print("1. celcius to faranhite")
        print("2. celcius to kelvin")
        print("3. faranhite to celcius")
        print("4. faranhite to celcius")   
        print("5. kelvin to celcius")
        print("6. kelvin to faranhite")
        print("7. EXIT")

        choice = input("Enter choice (1-7): ")

        if choice == "7":
            print("BYE")
            sys.exit()    

        elif choice in ["1", "2", "3", "4","5", "6"]:
            t = float(input("Enter temperature: "))

            if choice == "1":
                print(cel_to_far(t))
            elif choice == "2":
                print(cel_to_kel(t))
            elif choice == "3":
                print(far_to_cel(t))
            elif choice == "4":
                print(far_to_kel(t))
            elif choice == "5":
                print(kel_to_cel(t))
            elif choice == "6":
                print(kel_to_far(t))

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
