'''1.open the file
2. get the name& store it in the file for 6 times(Loopig)
3.Close the file'''
f = ''
try:
    f = open("student_list.txt", "w")
    i = 1
    while i<=6:
        name = input("Enter the name")
        f.write(name)
        f.write("\n")
        i = i+1
finally:
    f.close()


