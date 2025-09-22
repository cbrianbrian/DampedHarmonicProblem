import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt
import pandas as pd

fn = 'mass_spring_data.csv'
df = pd.read_csv(fn)
time_data = df['Time (s)']
displacement_data = df['Displacement (m)']

def damped_oscillator(t, alpha, beta, C1, C2):
    return np.exp(-alpha * t) * (C1 * np.cos(beta * t) + C2 * np.sin(beta * t))

popt, pcov = curve_fit(damped_oscillator, time_data, displacement_data)
alpha, beta, C1, C2 = popt

fitted_x = damped_oscillator(time_data, *popt)
plt.plot(time_data, displacement_data, 'o', label="Data")
plt.plot(time_data, fitted_x, '-', label="Fitted Curve")
plt.legend()
plt.show()

print('alpha = ', alpha)
print('beta = ', beta)
print('C1 = ', C1)
print('C2 = ', C2)




damping_coeff = alpha*2*3.5
print ('damping coeff, c =', damping_coeff)




spring_const = ((beta**2)*(3.5))+(((damping_coeff)**2)/(4*3.5))
print ('spring constant, k =', spring_const)