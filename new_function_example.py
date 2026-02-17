def greeting():
    """
    prints out a bunch of greetings in multiple languages
    :return: None
    """
    print("Hello")
    print("Hola")
    print("Bonjour")
    print("Ciao")
    print("Hallo")
    print("Privet")
    print("Ni Hao")

for i in range(10):
    greeting()
print("I can take a break")
for i in range(5):
    greeting()


def greeting2(name):
   """
    prints out a bunch of greetings in multiple languages
   :param name: the name of the person to greet
   :return:
   """
        print("Hello", name)
        print("Hola", name)
        print("Bonjour", name)
        print("Ciao", name)
        print("Bonjour", name)
        print("Ciao", name)
        print("Hallo", name)
        print("Privet", name)
        print("Ni Hao", name)


def greeting3(name):
   """
    prints out a bunch of greetings in multiple languages
   :param name: the name of the person to greet
   :return: the greeting string
   """

   message = ""
   message += f"Hello {name}\n"
   message += f"Hola {name}\n"
   message += f"Bonjour {name}\n"
   message += f"Ciao {name}\n"
   message += f"Hallo {name}\n"
   message += f"Privet {name}\n"
   message += f"Ni Hao {name}\n"

    print("Hello",name)
    print("Hola", name)
    print("Bonjour", name)
    print("Ciao", name)
    print("Bonjour", name)
    print("Ciao", name)
    print("Hallo", name)
    print("Privet", name)
    print("Ni Hao", name)
for i in range(10):
    greeting()
print("I can take a break")
for i in range(5):
    greeting2("John")

print(greeting3("Bob").replace("Bob","Billy Bob").upper())

def add_numbers(a, b, c)
    """
    adds two or three numbers
    :param a: first number
    :param b: second number
    :param c: third number
    :return: result of addition of two/three numbers
    """
    return a + b + c

print(add_numbers(1, 2, 3))
print(add_numbers(5, 7))

def factorial(n):
    """
    calculates the factorial of a number
    :param n: the number to calculate the factorial
    :return: factorial
    """

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def rec_factorial(n):
    if n == 1:
        return 1
    return n * rec_factorial(n - 1)

print(factorial(6))
print(rec_factorial(6))

def bond_greeting(first, last):
    """
    Does the bond greeting
    :param first: first name
    :param last: last name
    :return: the greeting
    """
    return f"The name is:{last}, {first} {last}"

print(bond_greeting("James", "Bond"))


def bond_greeting(first, last, lang):
    """
    Does the bond greeting
    :param first: first name
    :param last: last name
    :param lang: language
    :return: the greeting
    """
    if lang == "en":
        return english_greeting(first, last)
    elif lang == "fr":
        return french_greeting(first, last)
    elif lang == "esp":
        return spanish_greeting(first, last)

def english_greeting(first, last):
    return f"The name is:{last}, {first} {last}"

def french_greeting(first, last):
    return f"Je mapelle:Le{last}, {first} Le{last}"

def spanish_greeting(first, last):
    return f"Me llamo:{last}ito, {first}ito {last}ito"

print(bond_greeting("James", "Bond"))
print(bond_greeting("James", "Bond", "fr"))

