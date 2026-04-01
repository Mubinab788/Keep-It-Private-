#Class creation
class myClass:
    
    # private variable
    __privateVar = 27;
    
    #private method
    def __privMeth(self):
        print("I'm inside class myClass")
        
    #function to print value of private variables
    def hello(self):
        print("Private variable value: ", myClass.__privateVar)
        
#Object creation and method call
foo = myClass()
foo.hello()
foo.__priveMeth