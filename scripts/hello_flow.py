def greet(name):
    if name:
        print(f"hello {name}")
    else :
        print("hello stranger")
        
def print_number(num) :
    limit =num +1
    for i in range(1, limit):
        print(i)
    
def show_even(lists) :
    for i in lists:
        if i%2==0 :
            print(i)
# 1st function
name = input("enter name =") 
greet(name)

# 2nd function
num = int(input("enter no. = "))
print_number(num)

# 3rd function
lst = []
while True :
    
    numb = input("enter no. = ")
    if numb =="":
        break
    
    lst.append(int(numb))

show_even(lst)
