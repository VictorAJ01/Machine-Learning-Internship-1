def count(arg):
    even = 0
    odd = 0

    for i in arg:
        if i % 2 == 0:
            even += 1
        else:
            odd += 1
    return even, odd

lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even, odd = count(lst)

print("Even : {} and Odd : {}".format(even, odd))

def greetUser():
    name = input("What's your name? ")
    print(f"Hello, {name}! Nice to meet you.")

greetUser()