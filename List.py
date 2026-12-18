Emptylist  = []
print(Emptylist)
numlist = [1, 2, 3, 4, 5, 6]
print(numlist)

l1 = [5, 5 , 5] * 5
print(l1)

numlist = numlist[::-1]
print("Reverse list is:", numlist)

num = [2,3,4,5,6,3,54,8,]
sum = 0

for n in num:
    sum += n

print(sum)

Avg = sum/len(num)
print("Average is", Avg)

num.sort()
print("Sorted list", num)

words = ['xyx','abc','ywy']

count = 0
first = []

for w in words:
    if len(w)>1 :
        if w[0] == w[-1]:
            count +=1
            first.append(w)

print(first, count)