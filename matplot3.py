import random,numpy as np 
import matplotlib.pyplot as plt
ages = [random.randint(10,80) for i in range(20)]

print(ages)

bins = [0,10,20,30,40,50,60,70,80,90,100]

plt.hist(ages,bins,histtype="bar",rwidth = 0.8)
plt.xlabel("age interval")
plt.ylabel("Frequncy")
plt.title("Histogram")
plt.show()


x = [1,2,3,4,5,6,7,8,9]
y=[0,1,0,1,0,1,0,1,0]

plt.scatter(x,y,color = "blue",marker = "o",s = 50)

plt.xlabel("x interval")
plt.ylabel("y")
plt.title("Scatter Plot")
plt.show()

hours = [9,2,10,1,2] 
activities = ["sleeping","eating","studying","TV","Fun Time"]

clrs = ["c","m","r","b","g"]

plt.pie(hours,labels = activities, colors=clrs, shadow = True, startangle=90, counterclock=False)
plt.title("My Day Chart")
plt.show()

days = [1,2,3,4,5,6,7]
eating = [1,2,2,1,2,1,1]
sleeping = [9,9,9,9,9,11,11]
studying = [10,10,10,10,10,3,2]
fun = [1,1,2,2,1,4,5]
plt.plot([],[],color = "m",label = "eating",linewidth = 5)
plt.plot([],[],color = "c",label = "sleeping",linewidth = 5)
plt.plot([],[],color = "r",label = "studying",linewidth = 5)
plt.plot([],[],color = "b",label = "fun",linewidth = 5)

clrs = ["c","m","r","b"]

plt.stackplot(days,eating,sleeping,studying,fun,colors = clrs)

plt.xlabel("days")
plt.ylabel("activites")
plt.title("Day Chart")
plt.legend()
plt.show()

def f(v):
    return np.exp(-v)*np.cos(2*np.pi*v)

list1 = np.arange(0,5,0.1)
list2 = np.arange(0,5,0.02)

plt.figure()
plt.subplot(221)
plt.plot(list1,f(list1),"bo")
plt.subplot(224)
plt.plot(list2,np.cos(2*np.pi*list2))
plt.show()