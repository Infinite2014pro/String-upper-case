# create class
class IOString():
    
    # constructor to set default value
    def __init__(self):
        self.str1 = ""
        
    # function to get input from user
    def get_String(self):
        self.str1 = input("Enter string : ")
        
    # function to print the string in upper case
    def print_String(self):
        print("Result is :", self.str.upper())
        
    # Object creation
str = IOString()
    
    # Call functions
str.get_String()
str1.print_String()