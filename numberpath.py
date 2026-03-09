import numpy as np 
import matplotlib.pyplot as plt 

def p(k): # calculating P(k) via the recurrence relation
    if k == 1:
        return 1 # P(1) = 1
    if k == 2:
        return 0.5 # P(2) = 0.5
    
    # initial values 
    p1 = 1      
    p2 = 0.5

    # calculating p(k) using initial values 
    for i in range(3, k+1):
        p_new = 0.5 * (p1 + p2) # recurrence relation 
        p1, p2 = p2, p_new # updating variables 

    return p2

for i in range(1,26) : 
    print(i, p(i))

# storing values 
k_vals = [] # initialising 
p_vals = [] # initialising 
for i in range(1, 100):
    k_vals.append(i)
    p_vals.append(p(i))
    print(i, p(i))


# plotting k vs. p(k) for k = 1 to 100
plt.plot(k_vals, p_vals, marker='o')
plt.xlabel("k")
plt.ylabel("p(k)")
plt.ylim(0.65, 0.68)
plt.title("Recurrence Sequence p(k)")
plt.grid(True)
plt.axhline(2/3, linestyle='--', label="Limit = 2/3")
plt.legend()
plt.show()

def p_via_diff(k) : 
    p_via_diff = 2/3 - (2/3)*((-0.5)**k) # formula using d_k
    return p_via_diff


print(p_via_diff(25))

