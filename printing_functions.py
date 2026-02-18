def print_model(designs, completed_models):  # print_models() simulates printing the designs
    while designs:
        current_design = designs.pop()
        print(f"Printing model: {current_design}")
        completed_models.append(current_design)

def show_model(completed_model): # show models that have been printed
    print(f"\nThe following models have been printed:")
    for design in completed_model:
        print(design)