import tkinter as tk
from tkinter import messagebox

def validar_datos():
    try:
        inventario = int(entry_inventario.get())
        vendidos = int(entry_vendidos.get())

        if inventario < 0 or vendidos < 0:
            raise ValueError("Las cantidades no pueden ser negativas.")
        if vendidos > inventario:
            raise ValueError("La cantidad vendida no puede exceder el inventario.")

        restante = inventario - vendidos
        resultado_var.set(f"Inventario restante: {restante} unidades")

    except ValueError as e:
        messagebox.showerror("Error", str(e))
        resultado_var.set("")

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Gestión de Inventario - Frescura Natural")
ventana.geometry("400x250")

# Etiquetas y entradas
tk.Label(ventana, text="Cantidad en existencia:").pack(pady=(10,0))
entry_inventario = tk.Entry(ventana)
entry_inventario.pack()

tk.Label(ventana, text="Cantidad vendida:").pack(pady=(10,0))
entry_vendidos = tk.Entry(ventana)
entry_vendidos.pack()

# Botón de validación
tk.Button(ventana, text="Validar y Calcular", command=validar_datos).pack(pady=10)

# Resultado
resultado_var = tk.StringVar()
tk.Label(ventana, textvariable=resultado_var, fg="green").pack()

# Ejecutar aplicación
ventana.mainloop()
