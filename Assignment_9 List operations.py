# Assignment 1: List Operations 

data=[5,10,15,20,25,30]
print(data)
print("Max:",max(data))
print("Min:",min(data))
print("Sum:",sum(data))
for num in data:
    if num%2==0:
        print(num,"is Even Number")


#Assignment 2: Tuple and Set Practice 
# Part A (Tuple)

data=(5,10,15,20,25,5,10,25)
print(data)
print("Count of 25:",data.count(25))

#Part B (Set):

data={5,10,15,20,25,5,20,20}
print(data)
data.add(77)
print("After adding:",(data))
data.remove(10)
print("After adding:",(data))
