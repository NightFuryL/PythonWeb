var = 10
print(type(var))

var = "Hello, world"
print(type(var))

# bool -> True or False
# float -> 3.14
# int -> 42
# str -> "Hello, world"

# string comment

# multiply string comment
"""
comment1

fff
fff
"""

# + - / * %
print(2**4)  # exponentiation
print(7//2)  # floor division

if True:
    print("This is true")
    pass # do nothing
elif False:
    print("This is false")
    pass
else:
    print("This is else")
    pass
a = "True" if 5 > 10 else "False"
print(a)

# У Python тип даних прив'язується не до змінної а до значення яке ця змінна зберігає. Це і є динамічна типізація. В будь-який момент, у змінній можна зписати
# значення іншого типу данних, і це не буде помилкою
# У Python всі значення створюються в hеар. Єдине виключення, локальні змінні, які створююиься у функціях, локальні значення вони створюються в стек.

##### Cycles ######
while True:
    print("This is while loop")
    if True:
        pass
    break

for i in range(1, 2):
    print(i)
    if i == 5:
        break

###### Exceptions ######
try:
    raise Exception("This is exception")
except Exception as e:
    print(e)
finally:
    print("This is finally block")

###### Functions ######
def my_function():
    print("This is my function")

my_function()
print(my_function())
print(my_function.__name__)

def sample_with_args(arg1, arg2):
    print(f"arg1: {arg1}, arg2: {arg2}")

sample_with_args("Hello", "World")

def sample_wuth_type_args(arg1: int = 1, arg2: str = "Default") -> bool:
    print(f"arg1: {arg1}, arg2: {arg2}")
    return True

sample_wuth_type_args(10, "Hello")
sample_wuth_type_args(arg2="World", arg1=20)