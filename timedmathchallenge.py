import random
import time

OPERATORS = ["+", "-", "/", "*"]
MIN_OPERAND = 1
MAX_OPERAND = 10
TOTAL_PROBLEM = 5

def generate_problem():
    left = random.randint(MIN_OPERAND, MAX_OPERAND)
    right = random.randint(MIN_OPERAND, MAX_OPERAND)
    operator = random.choice(OPERATORS)
    A = str(left) + " " + operator + " " + str(right)
    answer = eval(A)
    return A, answer

wrong = 0
input("Press enter to start!")
print("---------------------")
start_time = time.time()

for i in range(TOTAL_PROBLEM):
    A, answer = generate_problem()
    while True:
        B = input("problem #" + str(i + 1) + ": " + A + " = ")
        if B == str(answer):
            break
        wrong += 1

end_time = time.time()
total_time = end_time - start_time

print("--------")
print("Well done! You finished in", total_time, "seconds!")
