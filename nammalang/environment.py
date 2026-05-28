# nammalang/environment.py

class Environment:
    def __init__(self, parent=None):
        self.parent = parent
        self.variables = {}

        # Built-in constant: nalla (None/Null)
        self.variables['nalla'] = None

    def declare_var(self, name, value):
        """Declares a new variable in the current scope."""
        if name in self.variables:
            # In a real language, we would raise a specific declaration error.
            raise Exception(f"RUNTIME ERROR: Variable '{name}' already declared.")
        self.variables[name] = value
        return value

    def assign_var(self, name, value):
        """Assigns a new value to an existing variable, searching parent scopes."""
        env = self.resolve(name)
        env.variables[name] = value
        return value

    def lookup_var(self, name):
        """Retrieves the value of a variable, searching parent scopes."""
        env = self.resolve(name)
        # Note: self.variables.get(name) will never return None if resolve succeeds
        return env.variables.get(name)

    def resolve(self, name):
        """Finds the environment (scope) where the variable is defined."""
        if name in self.variables:
            return self
        
        if self.parent is None:
            # If we reach the global scope and the variable isn't found
            raise Exception(f"RUNTIME ERROR: Variable '{name}' not defined.")
        
        return self.parent.resolve(name)