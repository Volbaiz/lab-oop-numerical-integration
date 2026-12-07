import math

from integrators import TrapezoidIntegrator, RectangleIntegrator, SimpsonIntegrator

def f(x):
    """ The integrand """
    return math.cos(x) * math.exp(-(x ** 2))    #(math.cos(x) - 1) / (x ** 2 )

def the_law_of_runge(n, integrator):
    """ Calculates tthe error using Runge`s rule"""
    I_h = integrator.integrate(n)
    I_h2 = integrator.integrate(n * 2)
    delta = (I_h2 - I_h) / (2 ** integrator.order - 1)
    I_clarifying  = I_h2 + delta
    return abs(delta), I_clarifying

def tolerance_of_n(integrator, tol = 1 * 1e-4): # what we need to achive Δ < ε 
    """ Calculates the minimum number of steps required to achive a given accuracy """
    n = 4
    delta, I_clarifying = the_law_of_runge(n, integrator)
    while delta > tol:
        n *= 2
        delta, I_clarifying = the_law_of_runge(n, integrator)
    return I_clarifying, abs(delta), n * 2 

def main():
    """ Calculate final results"""
    a, b = 0, 1

    rectangle_integrator = RectangleIntegrator(a, b, f)
    trapezoid_integrator = TrapezoidIntegrator(a, b, f)
    simpson_integrator = SimpsonIntegrator(a, b, f)

    full_integrators = []
    full_integrators.append(rectangle_integrator)
    full_integrators.append(trapezoid_integrator)
    full_integrators.append(simpson_integrator) 


    for integrator in full_integrators:
        print(integrator)
        integral_result, final_error, final_steps = tolerance_of_n(integrator)
        print(f"final result of integration is: {integral_result:.9f}, \n final error is: {final_error:.11f}, \n the final quantity of steps is {final_steps}.")
        print(integrator)
        print("------------------------------------------------------------\n\n\n")

if __name__ == "__main__":
    main()
    







 


