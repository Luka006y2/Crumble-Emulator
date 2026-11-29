class Test1:
    def __init__(self, dato1, dato2):
        self.dato1 = dato1
        self.dato2 = dato2

class Test2:
    def __init__(self, dato1, dato2):
        self.dato1 = dato1
        self.dato2 = dato2

test_object_1 = Test1(None, 2)
test_object_2 = Test2(1, 2)

test_var_1 = test_object_1
test_var_2 = test_object_2
print(test_var_1)
print(test_var_2)
if not isinstance(test_object_1, Test2):
    test_var_1, test_var_2 = test_object_2, test_object_1

print(test_var_1)
print(test_var_2)

print(test_object_1.dato1)
test_object_1.dato1 = 10
print(test_object_1.dato1)