def calculateGmean(a, b):
    mean = (a*b)/(a+b)
    print(mean)
def isGreater(a, b):
    if (a>b):
        print("first number is greater than second number")
    else:
        print("second number is greater than first number")
a = 9
b = 5
isGreater(a, b)

gmean1 = (a*b)/(a+b)
#print("gmean:", gmean1)
calculateGmean(a, b)
C = 8
D = 7
#gmean2 = (C*D)/(C+D)
#print("gmean:", gmean2)
calculateGmean(C, D)
