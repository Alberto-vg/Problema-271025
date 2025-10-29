# Dado el string
exp = '3+4+5-4*44+3/5+33-22+3*5*5'

# Convertir el string en una lista de caracteres
exp = list(exp)

# Paso 1: crear una lista de números y operadores separados
nums = []
ops = []
num = ''

for c in exp:
    if c.isdigit() or c == '.':
        num += c
    else:
        nums.append(float(num))
        ops.append(c)
        num = ''
nums.append(float(num))

# Paso 2: resolver * y /
i = 0
while i < len(ops):
    if ops[i] == '*':
        r = nums[i] * nums[i+1]
        nums[i] = r
        nums.pop(i+1)
        ops.pop(i)
    elif ops[i] == '/':
        r = nums[i] / nums[i+1]
        nums[i] = r
        nums.pop(i+1)
        ops.pop(i)
    else:
        i += 1

# Paso 3: resolver + y -
i = 0
while i < len(ops):
    if ops[i] == '+':
        r = nums[i] + nums[i+1]
    elif ops[i] == '-':
        r = nums[i] - nums[i+1]
    nums[i] = r
    nums.pop(i+1)
    ops.pop(i)

# Resultado final
print("Resultado:", nums[0])

