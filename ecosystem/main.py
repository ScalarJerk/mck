import pandas as pd
from mckinseysolvegame import Solver

# read the Excel file into a DataFrame
df = pd.read_excel('species.xlsx')

solver = Solver()
result = solver.solve_from_dataframe(df)
for species_set, output in result.items():
    print(f"Species Set: {species_set}")
    print(output)