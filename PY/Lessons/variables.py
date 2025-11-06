# scope of variables

name = "Klein" #this is a global variable declared outside any function and accessible in any function
def print_name(name):
    print (f"My name is {name}!")
    
def greet():
     my_name = "Klein" #this is a local variable declared within a function and only accessible within the function it is declared.
     print(f"Hello, {my_name}!")         
    
    
print_name(name)
greet()