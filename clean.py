
import nbformat

notebook_path = r"C:\Users\Octaloop\Desktop\My Project\Heart_Disease_Prediction_Using_Machine_Learning(1).ipynb"

with open(notebook_path, "r", encoding="utf-8") as f:
    nb = nbformat.read(f, as_version=4)

if "widgets" in nb.metadata:
    del nb.metadata["widgets"]

with open(notebook_path, "w", encoding="utf-8") as f:
    nbformat.write(nb, f)

print("Notebook cleaned successfully.")
