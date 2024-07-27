import numpy as np
import random
a=[ [0,0,0,0],
    [0,0,0,0],
    [0,0,0,0],
    [0,0,0,0]  ]

i = random.randint(0,3)
j = random.randint(0,3)
value=[2,2,2,2,2,2,4]
x = random.choice(value)
a[i][j] = x
for i in a:
    print("  ".join(map(str,i)))

print('Please read the legends for this game:\nPress\'w\' to move upwards,\nPress\'s\' to move down\nPress\'a\' to move leftwards\nPress\'d\'to move right')

def adding_up(a):
    for j in range(4):
        for i in range(3):
            x=0

            z=i+1
            while a[i][j]!=a[z][j] and z<3:
                while a[z][j]!=0:
                    x=x+1
        
                    break
                z=z+1

            if a[i][j]==a[z][j] and x==0:
                a[i][j]=a[i][j]+a[z][j]
                a[z][j]=0
                 
def sorting_up(a):
    for j in range (4):
        for i in range (4):
            if a[i][j]==0:
                while i<3:
                    z=i+1
                    while a[z][j]==0 and z<3:
                        z=z+1
                    if a[z][j]!=0:
                        a[i][j]=a[z][j]
                        a[z][j]=0
                    i=i+1


def adding_left(a):
    for i in range(4):
        for j in range(3):
            x=0
            z=j+1
            while a[i][j]!=a[i][z] and z<3:
                while a[i][z]!=0 and a[i][z]!=a[i][j]:
                    x=x+1
                    break
                z=z+1
            if a[i][j]==a[i][z] and x==0:
                a[i][j]=a[i][j]+a[i][z]
                a[i][z]=0
                
def sorting_left(a):
    for i in range (4):
        for j in range (4):
            if a[i][j]==0:
                while j<3:
                    z=j+1
                    while a[i][z]==0 and z<3:
                        z=z+1
                    if a[i][z]!=0:
                        a[i][j]=a[i][z]
                        a[i][z]=0
                    j=j+1


def adding_down(a):
    for j in range(4):
        for i in range(3,0,-1):
            x=0
            z=i-1
            while a[i][j]!=a[z][j] and z>0:
                while a[z][j]!=0 and a[z][j]!=a[i][j]:
                    x=x+1
                    break
                z=z-1

            if a[i][j]==a[z][j] and x==0:
                a[i][j]=a[i][j]+a[z][j]
                a[z][j]=0
def sorting_down(a):
    for j in range (4):
        for i in range (3,-1,-1):
            if a[i][j]==0:
                while i>0:
                    z=i-1
                    while a[z][j]==0 and z>0:
                        z=z-1
                    if a[z][j]!=0:
                        a[i][j]=a[z][j]
                        a[z][j]=0
                    i=i-1


def adding_right(a):
    for i in range(4):
        for j in range(3,0,-1):
            x=0
            z=j-1
            while a[i][j]!=a[i][z] and z>0:
                if a[i][z]!=0 and a[i][z]!=a[i][j]:
                    x=x+1 
                z=z-1
            if a[i][j]==a[i][z] and x==0:
                a[i][j]=a[i][j]+a[i][z]
                a[i][z]=0

def sorting_right(a):
    for i in range (4):
        for j in range (3,-1,-1):
            if a[i][j]==0:
                while j>0:
                    z=j-1
                    while a[i][z]==0 and z>0:
                        z=z-1
                    if a[i][z]!=0:
                        a[i][j]=a[i][z]
                        a[i][z]=0
                    j=j-1



t=input("Enter which direction you want to move, \'w\' to move upward or \'s\' to move down or \'a\' to move left or \'d\' to move to right:")
while t!='n':
   
    if t=='w':
        adding_up(a)
        sorting_up(a)
    elif t=='a':
        adding_left(a)
        sorting_left(a)
    elif t=='s':
        adding_down(a)
        sorting_down(a)
    elif t=='d':
        adding_right(a)
        sorting_right(a)
    else:
        
        print("Enter a valid input or \'n\' for stopping!")
    
    b=[]
    for i in range (4):
        for j in range(4):
            if a[i][j]==0:
                k=[i,j]
                b.append(k)
                m=0
    if m==0:
        b=np.array(b)
        n=b.shape[0]
    else:
        print("Please try again")
        break
    if t=='w' or t=='s' or t=='a' or t=='d':
        if n>=0:
            x=random.randint(0,n-1)
        i,j=b[x]
        x=random.choice(value)
        a[i][j]=x
    if t=='w' or t=='s' or t=='a' or t=='d':
        for i in a:
            print("  ".join(map(str, i)))
    z=1
    j=0
    c=0
    while j<4:
        for i in range(0,4):
            if a[i][j]==2048:
                j=4
                c=c+1
                print('j=',j)
                break
            z=z+1
        if c==1:
            print("YOU WIN!!!")
        
        else:
            t=input("\nEnter which direction you want to move:")
            j=4
        j=j+1
    if c==1:
        t='n'
        
if t=='n':
    print("\nThank you...")


        
