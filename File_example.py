try:
    open('/Users/paulinagomez/PycharmProjects/programmingsessions9and10/text.txt')
    print("File opened")
    content = fd.read()
    print(content)
    fd.close()
    print("File closed")
except FileNotFoundError:
    print("File not found")


try:
    with open('text.txt'):
        print("File opened")
        content = fd.read()
        print(content)
    print("File closed")
except FileNotFoundError:
    print("File not found")

#safer way is to read the file line by line
with open('text.txt') as fd:
    for line in fd:
        print(line)


