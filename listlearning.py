# l = [4
# 
# L =  [1, 4, 35, 1, 2, 3, 4, 5]
# print(l)
# # l.append(6)
# l.sort()
# print(l)
# l = [ 1, 2, 3, 4, 5, 6, 1, 1, 10]
# print(l.index(1))
# print(l)
# print(l.count(1))
# m = l
# m[0] = 0
# print(l)
# m = [900, 1000, 1100]
# l.extend(m)
# print(l)
 
# l = [11, 45, 1, 2, 4, 6, ]
# m  = [ 900, 1000, 1100]
# k = l + m 
# print(k) 

# tup = (1, 244, 565, 56, 7, 8)
# print(type(tup), tup)
# print(tup[0])
# print(tup[2])
# print(tup[3])
# print(tup[4])
# print(tup[5])
# print(tup[0:3])
# print(tup[1:4])
# print(tup[1:3])

countries = ("Spain", "Italy", "India", "England", "Germany")
temp = list(countries)
temp.append("Russia")             add item
temp.pop(3)                       remove item 
temp[2] = "Firland"               change item
countries = tuple(temp)
print = countries