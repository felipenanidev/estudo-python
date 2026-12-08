#Fixação adicional: Compare !(a || b) com !a && !b nas quatro combinações.

# 1. True e True
a = True
b = True
print(not (a or b), not a and not b)    # False False

# 2. True e False
a = True
b = False
print(not (a or b), not a and not b)    # False False

# 3. False e True
a = False
b = True
print(not (a or b), not a and not b)    # False False

# 4. False e False
a = False
b = False
print(not (a or b), not a and not b)    # True True