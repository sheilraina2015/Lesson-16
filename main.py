def cube(num):
    return num*num*num
def by3(num):
    if num %3 == 0:
        return cube(num)
    else:
        return False
print(by3(9))
print(by3(4))