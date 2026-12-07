class BaseIntegrator:
    """ A base class for the numerical computation of definite integrals """
    order, method_name = 0, "Does not know yet" 

    def __init__(self, a, b, function):
        """" Initialises the integrator and checks the limits"""
        self.last_result = None
        self.func = function
        logic_res = self.validate_bounds(a, b)
        if logic_res == False:
            print("Your boundaries are not correct")
            raise ValueError(" 'b' should be greater than 'a' ")
        self.a, self.b = float(a), float(b)

        
    def __str__(self):
        """" Returns a textual description of the method / limits / accuracy"""
        return f"The formula of calculation is: {self.method_name} on the interval [{self.a}; {self.b}] with order of accuracy O(h^{self.order}). And the last result of integration is equal to {self.last_result}."

    # def show_lust_result(self):
    #     """" Returns the last result of integration  or None if the integration has not been performed yet """
    #     print(f"The last result of integration {self.method_name} is equal to {self.last_result}.")
    
    @staticmethod    #не підставлятм self автоматично.
    def validate_bounds(a, b):
        """" Checks whether the condition a < b is True"""
        logic_res = a < b
        return logic_res

    def integrate(self, n):
        """ Placeholder """
        raise NotImplementedError("the function will be here later")

    @classmethod # self -> cls
    def from_dictionary(cls, function, params):
        """" Creats an instance of the dictionary"""
        a = params['a']
        b = params['b']
        return cls(a, b, function)

class RectangleIntegrator(BaseIntegrator):
    """" An integrator based on te formula for the mean rectangles"""
    order, method_name = 2, "RECTANGLES"

    def __init__(self, a, b, function):
        super().__init__(a, b, function)

    def integrate(self, n):
        if n <= 0:
            raise ValueError("The quantity of steps are lower than 0!!!")  
        else:
            total_high = 0
            h = (self.b - self.a) / n
            for i in range(n): # i = 0, 1, 2, ..., n-1
                total_high += self.func(self.a + (i * h + h / 2))
        self.last_result = total_high * h
        return self.last_result

class TrapezoidIntegrator(BaseIntegrator):
    """ An integrator based on the formula for the trapezoidal rule integrator """
    order, method_name = 2, "TRAPEZOID"
     
    def __init__(self, a, b, function):
        super().__init__(a, b, function)

    def integrate(self, n):
        if n <= 0:
            raise ValueError("The quantity of steps are lower than 0!!!")
        else:
            total_high = 0
            h = (self.b - self.a) / n
            for i in range(n):
                total_high += 0.5 * (self.func(self.a + i * h) + self.func(self.a + (i + 1) * h))
        self.last_result = total_high * h
        return self.last_result

class SimpsonIntegrator(BaseIntegrator):
    """ An integrator based on the Simpson`s rule """
    order, method_name = 4, "SIMPSON"

    def __init__(self, a, b, function):
        super().__init__(a, b, function)

    def integrate(self, n):
        if n <= 0:
            raise ValueError("The quantity of steps are lower than 0!!!")
        else:
            total_high = 0
            h = (self.b - self.a) / n
            for i in range(n):
                total_high += (1 / 6) * ((self.func(self.a + i * h) + self.func(self.a + (i + 1) * h)) + 4 * (self.func(self.a + (i * h + h / 2))))
        self.last_result = total_high * h
        return self.last_result




    

