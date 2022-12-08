import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
import pandas as pd

root = tk.Tk()
root.title("Excel File Reader")

def browse_file1():
   global file1
   file1 = filedialog.askopenfilename(initialdir = "/", title = "Select the first excel file", filetypes = (("Excel files",".xlsx"),("all files",".*")))
   
def browse_file2():
   global file2
   file2 = filedialog.askopenfilename(initialdir = "/", title = "Select the second excel file", filetypes = (("Excel files",".xlsx"),("all files",".*")))

def read_files():
   df1 = pd.read_excel(file1)
   df2 = pd.read_excel(file2)


browse_file1_button = tk.Button(root, text = "Browse for first file", command = browse_file1)
browse_file2_button = tk.Button(root, text = "Browse for second file", command = browse_file2)

browse_file1_button.pack()
browse_file2_button.pack()


root.mainloop()

print(read_files())