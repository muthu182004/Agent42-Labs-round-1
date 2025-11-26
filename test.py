class Add:
    def __init__(self):
        print("Enter the Value with Spaces")
        self.value  = input("Enter the Values: ")
        
    def sum(self):
        num = list(map(int,self.value.split()))
        sum = 0
        for i in num:
            sum +=i
        print("Sum of the Given values: ",sum)
        
while True:
    ch = int(input("Press 1 to Start\nPress 2 to Exit\nSelect any 1:"))
    if ch==1:
        print("----------------------------------------")
        s = Add()
        s.sum()
        print("----------------------------------------")
    elif ch==2:
        print("Thank you for using....")
        break
    else:
        print("------------INVALID CHOICE---------------")

        
      

        

        
        



