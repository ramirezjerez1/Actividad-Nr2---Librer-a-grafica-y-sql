from tkinter import *
from tkinter import messagebox
import sqlite3
from tkinter import ttk

ventana = Tk()
ventana.title = ("Ejercicio completo con tkinter | Profe: Luis ")
ventana.geometry("500x500")
ventana.config(bd=25)

conexion = sqlite3.connect("resultado.db")
cursor = conexion.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS resultados (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                resultado REAL NOT NULL)''')
conexion.commit()
conexion.close()

numero1 = StringVar()
numero2 = StringVar()
numero3 = StringVar()  
resultado = StringVar()
numero1.set("")
numero2.set("")
numero3.set("")

def guardar_resultado(res):
    conexion = sqlite3.connect("resultado.db")
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO resultados (resultado) VALUES (?)", (res,))
    conexion.commit()
    conexion.close()

def mostrar_registros(): 
    conexion = sqlite3.connect("resultado.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM resultados")
    registros = cursor.fetchall()
    conexion.close()
    
    ventana_reg = Toplevel()
    ventana_reg.title("Historial de Resultados")
    
    texto = Text(ventana_reg)
    texto.pack()
    
    for registro in registros:
        texto.insert(END, f"ID: {registro[0]} - Resultado: {registro[1]}\n")

def sumar():
    try:
        res = float(numero1.get()) + float(numero2.get()) + float(numero3.get())
        resultado.set(res)
        guardar_resultado(res) 
        mostrarResultado()
    except:
        messagebox.showerror("Error", "Introduce bien los datos")
        numero1.set("")
        numero2.set("")
        numero3.set("")

def restar():
    try:
        res = float(numero1.get()) - float(numero2.get()) - float(numero3.get())
        resultado.set(res)
        guardar_resultado(res) 
        mostrarResultado()
    except:
        messagebox.showerror("Error", "Introduce bien los datos")
        numero1.set("")
        numero2.set("")
        numero3.set("")

def multiplicar():
    try:
        res = float(numero1.get()) * float(numero2.get()) * float(numero3.get())
        resultado.set(res)
        guardar_resultado(res) 
        mostrarResultado()
    except:
        messagebox.showerror("Error", "Introduce bien los datos")
        numero1.set("")
        numero2.set("")
        numero3.set("")

def dividir():
    try:
        if float(numero2.get()) == 0 or float(numero3.get()) == 0:
            messagebox.showerror("Error", "No se puede dividir entre cero")
            return
        res = float(numero1.get()) / float(numero2.get()) / float(numero3.get())
        resultado.set(res)
        guardar_resultado(res)
        mostrarResultado()
    except:
        messagebox.showerror("Error", "Introduce bien los datos")
        numero1.set("")
        numero2.set("")
        numero3.set("")

def mostrarResultado():
    messagebox.showinfo("Resultado", f"El resultado de la operación es: {resultado.get()}")

marco = Frame(ventana, width=300, height=250)
marco.config(
    padx=15,
    pady=15,
    bd=5,
    relief=SOLID
)
marco.pack(side=TOP, anchor=CENTER)
marco.pack_propagate(False)

Label(marco, text="Primer número: ").pack()
Entry(marco, textvariable=numero1, justify="center").pack()

Label(marco, text="Segundo número: ").pack()
Entry(marco, textvariable=numero2, justify="center").pack()

Label(marco, text="Tercer número: ").pack()  # 2. Nuevo campo
Entry(marco, textvariable=numero3, justify="center").pack()

Label(marco, text="").pack()

Button(marco, text="Sumar", command=sumar).pack(side="left", fill=X, expand=YES)
Button(marco, text="Restar", command=restar).pack(side="left", fill=X, expand=YES)
Button(marco, text="Multiplicar", command=multiplicar).pack(side="left", fill=X, expand=YES)
Button(marco, text="Dividir", command=dividir).pack(side="left", fill=X, expand=YES)

Button(ventana, text="Mostrar Historial", command=mostrar_registros).pack(pady=10)

ventana.mainloop()