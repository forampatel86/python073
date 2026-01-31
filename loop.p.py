for i in range(1, 6):
   print("*" * i)

for i in range(5, 0, -1):
    print("*" * i)

def bargraph(n):
    for i in n:
         print('* '*i)
n=[2,10,4,0,5]         
bargraph(n)

def bargraph(n):
    for i in reversed(n):
       print('* ' * i)
n = [2, 10, 4, 0, 5]
bargraph(n)

def bargraph(n):
    for i in  n:
        r=max(n)
        c=len(n)
    for i in range(1,r+1):
      for j in range(1,c+1):
        if r-n[j-1]>=i:
               print('* ',end=' ')
        else:
            print(' ',end=' ')
            print()
n=[2, 4, 0, 5, 6,4]
bargraph(n)
 
class bike:
    def _init_(self,m,y,c):
        self.model=m
        self.year=y
        self.color=c       
    def speed(self):
        return "the bike is moving at 20mph"
    def display(self):
        return "this is a{self.year}{self.color}{self.model} bike"


bullet = bike("bullet",2020,"black")
print(bullet.speed())
print(bullet.display())

           
