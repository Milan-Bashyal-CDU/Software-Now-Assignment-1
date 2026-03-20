#Prajit Maharjan (S400149)

#getting the input
numbers = int(input("Enter a number (maximum 100): "))

#setting minimum and max limit
if numbers > 100 or numbers < 2:
    print("Please enter a number between 2 and 100. ")
else:
    primes = [] #to store prime numbers

#funvtion to check prim numbers
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True
    
#find prime numbers
    for i in range(2, numbers + 1):
        if is_prime(i):
            primes.append(i)

#sisplaying results
    print("Prime numbers found:", primes) 
    print("Total Primes found:", len(primes) )
    print("Largest prime number:", max(primes))
    print("Smallest Prime Number:", min(primes))
    print("Sum of prime numbers:", sum(primes))