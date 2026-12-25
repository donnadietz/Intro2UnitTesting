# author: Dietz
# DATA 410/610 American University
# Project Zero
# Introduction to Unit Testing

# Step One: Run the Unit Test and see that there are no errors!
# Step Two: Comment lines 10, 14, and 30 to deactivate the answer key.
# Step Three: Run the Unit Test and see that the errors are now visible!

import ProjectZeroKey as k


def euclid(a,b):
    return k.euclid(a,b)
    if a<b:
        a, b = b, a
    while a%b > 3:  # Step Four: Change the three in this line to a zero.     
        a, b = b, a%b
    return b    
    # Step Five: Run the Unit Test again and see that some errors are fixed.

def coprime(L):
    for i in range(len(L)-1):
        for j in range(i+1,len(L)):
            if euclid(L[i],L[j])>1:
                return False
    return True        

def fibonacci(n):
    return k.fibonacci(n)
    v=[0]*n    
    v[0]=1
    if n==1:
        return v
    # Since this is Python, the indentation matters! Be careful!
    # Step Six: Uncomment the following three lines by removing the # symbols.
    #v[1]=1
    #if n==2:
    #    return v
    for i in range(2,n):
        v[i]=v[i-1]+v[i-2]
    return v


# Step Seven: Create a new error on purpose somewhere in one function.
# Step Eight: Circumvent your messed up code by using the Key again.

# At the top of your code, re-insert:
# import ProjectZeroKey as k
# Then, at the top of your messed up function, for example, euclid, write
# def euclid(a,b):
#     return k.euclid(a,b)
# leaving the rest of the code unchanged.

