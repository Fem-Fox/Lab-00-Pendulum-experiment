import numpy as np

# Calculates g from the period data and length form the pendulum

def g_calc(T,L):
    
    return (4*(np.pi)**2/T**2)*L

list_T = np.array([1.407, 1.337, 1.262, 1.172, 1.106, 1.016, 0.916])
list_L = np.array([0.5, 0.45, 0.4, 0.35, 0.30, 0.25, 0.20])

# Calculates the average value of g

def av_g():
    average = sum(g_calc(list_T,list_L))/len(list_T)
    print(average)

# Calculates the uncertainty in T squared, T represents the period

def uncertainty_T_sqr(T):
    delta_T = 0.02
    T_sqr = T**2
    # n is the power T is being raised to so it is 2
    n = 2

    delta_T_sqr = T_sqr*n*(delta_T/T)

    print(delta_T_sqr)

uncertainty_T_sqr(list_T)




'''
Result checks

uncertainties:

[0.05628 0.05348 0.05048 0.04688 0.04424 0.04064 0.03664]

'''