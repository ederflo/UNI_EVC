import matplotlib.pyplot as plt
import numpy as np

# Für x > 0 (um x=0 nicht zu erreichen)
x_positive = np.linspace(0.01, 1, 1000)
y_positive = np.sin(1/x_positive)

# Für x nahe 0, um die hohe Oszillation zu zeigen
x_near_zero = np.linspace(0.001, 0.01, 1000)
y_near_zero = np.sin(1/x_near_zero)

plt.figure(figsize=(10, 6))
plt.plot(x_positive, y_positive, label='x in [0.01, 1]')
plt.plot(x_near_zero, y_near_zero, label='x in [0.001, 0.01]', color='red')
plt.axhline(y=1, color='grey', linestyle='--', linewidth=0.7)
plt.axhline(y=-1, color='grey', linestyle='--', linewidth=0.7)
plt.xlabel('x')
plt.ylabel('f(x) = sin(1/x)')
plt.title('Skizze von f(x)=sin(1/x)')
plt.legend()
plt.show()