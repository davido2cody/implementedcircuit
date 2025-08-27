# Example values (binary inputs)
a = 1  # 0001
b = 0  # 0000
c = 1  # 0001

# Simulating a circuit with bitwise operations
step1 = a & b      # AND gate
step2 = a | c      # OR gate
step3 = step1 ^ step2  # XOR gate
final_output = ~step3  # NOT gate

print("Final Output:", final_output)
