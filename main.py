import math

from integrators import TrapezoidIntegrator, RectangleIntegrator, SimpsonIntegrator

def f(x):
    """ The integrand """
    return math.cos(x) * math.exp(-(x ** 2))       #(math.cos(x) - 1) / (x ** 2 )

def the_law_of_runge(n, integrator):
    """ Calculates tthe error using Runge`s rule"""
    I_h = integrator.integrate(n)
    I_h2 = integrator.integrate(n * 2)
    delta = (I_h2 - I_h) / (2 ** integrator.order - 1)
    I_clarifying  = I_h2 + delta
    return abs(delta), I_clarifying

def tolerance_of_n(integrator, tol = 6 * 1e-5): # what we need to achive Δ < ε 
    """ Calculates the minimum number of steps required to achive a given accuracy """
    n = 4
    delta, I_clarifying = the_law_of_runge(n, integrator)
    while delta > tol:
        n *= 2
        delta, I_clarifying = the_law_of_runge(n, integrator)
    return I_clarifying, abs(delta), n * 2 








 


