new_file = open('helllooo.py', 'x')
new_file.close()


import os
print("Checking if my_file exists or not....")
if os.path.exists("codingal.txt"):
    os.remove("codingal.txt")
else:
    print("The file does not exists")

my_file = open("codingal.txt", "w")
my_file.write("Hi! I am penguin and I am 1 trillion yrs old")
my_file.close()

os.remove('codingal.txt')

os.rmdir('New folder')
