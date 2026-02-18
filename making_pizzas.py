import pizza
# All you need to know is that any function defined in pizza.py will now be available in making_pizzas.py.
# To call a function from an imported module, enter the name of
# the module you imported, pizza, followed by the name of the function, make_pizza(), separated by a dot (module_name.function_name())
pizza.make_pizza(16, 'pepperoni')
pizza.make_pizza(19, 'mushroom', 'cheese', 'olives')