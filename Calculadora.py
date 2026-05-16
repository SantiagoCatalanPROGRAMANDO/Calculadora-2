import tkinter as tk

expresion = ""

def pulsar(tecla):
    global expresion
    expresion += str(tecla)
    entrada_var.set(expresion)

def calcular():
        global expresion
        try:
            resultado = str(eval(expresion))
            entrada_var.set(resultado)
            expresion = resultado
        except:
            entrada_var.set("Error")
            expresion= ""

def limpiar():
            global expresion
            expresion = ""
            entrada_var.set("")

#------------------
# INTERFAZ


ventana = tk.Tk()
ventana.title("Calculadora de SOPITAX")
ventana.resizable(False, False)

entrada_var = tk.StringVar()

entrada = tk.Entry(
      ventana,
      textvariable=entrada_var,
      font=("Arial", 20), 
      bd=10,
      insertwidth=2,
      width=14,
      borderwidth=4,
      justify="right"
      )
entrada.grid(row=0, column=0, columnspan=4)

botones = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("C",4,2), ("+",4,3),
    ("=",5,0)
]

for (texto, fila, columna) in botones:
    if texto == "=":
        b = tk.Button(
            ventana,
            text=texto,
            padx=94,
            pady=20,
            font=("Arial", 14),
            command=calcular
        )
        b.grid(row=fila, column=columna, columnspan=4)
    elif texto == "C":
        b = tk.Button(
            ventana,
            text= texto,
            padx=94,
            pady=20,
            font=("Arial", 14),
            command=limpiar
        )
        b.grid(row=fila, column=columna, columnspan=1)
    else:
        b = tk.Button(
            ventana,
            text=texto,
            padx=94,
            pady=20,
            font=("Arial", 14),
            command=lambda
            t=texto: pulsar(t)
        )
        b.grid(row=fila, column=columna)
        
ventana.mainloop()