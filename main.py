num = int(input("Enter a number: "))

  if num % 2 == 0:
    print(num, "is EVEN")
else:
    print(num, "is ODD")

if num > 1:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            print(num, "is NOT a prime number")
            break
    else:
        print(num, "is a PRIME number")
else:
    print(num, "is NOT a prime number")
else:
    print("Invalid input! Please enter an INTEGER.")    
