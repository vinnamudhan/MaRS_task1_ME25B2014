#MaRS task_1
#question 4
#ROLL : ME25B2014


k=3 #window size

def Muchiko(data):
    result=[]
    for i in range(len(data)-k+1): #total no. of full windows of size k is len-k+1
        window=data[i:i+k]
        avg = sum(window)/k
        result.append(avg)
    return result
        
def Sanchiko(data):
    result=[]
    for i in range(len(data)-k+1):
        window=data[i:i+k]
        window.sort() #sorting in place
        result.append(window[k//2])
    return result
 
def variance(arr):
    mean = sum(arr)/len(arr)
    total=0
    for x in arr:
        total+=(x-mean)**2
    var=total/len(arr)
    return var

#reading the file
file=open("log.txt","r")
data=[]
value=file.readline()
while value!="": #loop which checks for end of file
    data.append(int(value.strip()))
    value=file.readline()
file.close()

if data==[]:
    print("Empty file!")
    #if the file is empty, the program exits
    exit()
if len(data)<k:
    print("Not enough values for the given window size")
    #if the no. of elements in data is less than the window size, the program exits
    exit()
    
m=Muchiko(data) #applying muchiko
s=Sanchiko(data) #applying sanchiko
h=Muchiko(s) #applying sanchiko first to remove spikes, then applying munchiko to smooth the data

#variance is a quantity which tells us how much the elements of a data varies. less variation means less noise and more smoothness. 
vm=variance(m)
vs=variance(s)
vh=variance(h) 
#we choose the one with the least variance
print("Final Output",end=" : ")
if vm<=vs and vm<=vh:
    print(m)
elif vs<=vm and vs<=vh:
    print(s)
else:
    print(h)
