# file=open("file-read.py","r")
# action=file.read()
# print(action)
# file.close()
# with open("sample.txt","r") as file:
#     print(file.read())

# file=open("sample.txt","r")
# action=file.read(5)
# print(action)
# file.close()

# file=open("sample.txt","r")
# for i in file:
#     print(i)
# file.close()

with open("sample.txt","r") as file:
    for line in file:

        temp=line.strip()
        print(temp)
