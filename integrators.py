class BaseIntegrator:
    """ A base class for the numerical computation of definite integrals """
    order, method_name = 0, "Does not know yet" 

    def __init__(self, a, b, function):
        """" Initialises the integrator and checks the limits"""
        self.func = function
        logic_res = self.validate_bounds(a, b)
        if logic_res == False:
            print("Your boundaries are not correct")
            raise ValueError(" 'b' should be greater than 'a' ")
        self.a, self.b = float(a), float(b)
        
    def __str__(self):
        """" Returns a textual description of the method / limits / accuracy"""
        return f"The formula of calculation is: {self.method_name} on the interval [{self.a}; {self.b}] with order of accuracy O(h^{self.order})"

    @staticmethod    #не підставлятм self автоматично.
    def validate_bounds(a, b):
        """" Checks whether the condition a < b is T"""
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

    

