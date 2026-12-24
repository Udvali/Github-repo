#F=A*(K^0,3)(L^0,7) helbertei A, K, L huwisagch awah function

def F(A, K, L):
  #  print(f'arguments are A={A}, K={K}, L={L}')
    return A * (K ** (0.3)) * (L ** (0.7))

x= F(1, 10, 100)
print(x)

import numpy as np
x= np.arange(1, 10, 0.1)
#print(x)
print(F(x,x,x))