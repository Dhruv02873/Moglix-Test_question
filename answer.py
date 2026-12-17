def func(x):
    l = [-1]
    max_length = 0
    for i in range(len(x)):
        if x[i] == '(':
            l.append(i)
        else:
            l.pop()
            if not l:
                l.append(i)
            else:
                max_length = max(max_length, i - l[-1])
    return max_length
x = input("Enter string: ")
print(func(x))
