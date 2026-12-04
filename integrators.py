class BaseIntegrator:
    order, method_name = 0, "Does not know yet" 

    def __init__(self, a, b, function):
        self.func = function
        logic_res = self.validate_bounds(a, b)
        if logic_res == False:
            print("Your boundaries are not correct")
            raise ValueError(" 'b' should be greater than 'a' ")
        self.a, self.b = float(a), float(b)
        
    def __str__(self):
        return f"The formula of calculation is: {self.method_name} on the interval [{self.a}; {self.b}] with order of accuracy O(h^{self.order})"
    
    

