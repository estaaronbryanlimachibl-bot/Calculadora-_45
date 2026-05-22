import tkinter as tk

class Calculadora:
    def __init__(self, window):
        self.window = window
        self.window.title("Calculadora")
        self.window.geometry("300x450")
        self.window.configure(bg="#202020")  # Fondo oscuro

        # Variable para almacenar el texto de la pantalla
        self.ecuacion = ""
        
        # Pantalla de visualización
        self.pantalla = tk.Entry(window, font=("Arial", 24), bd=0, bg="#202020", fg="#ffffff", justify="right")
        self.pantalla.pack(expand=True, fill="both", padx=10, pady=10)

        # Configuración de los botones (Texto, Fila, Columna)
        botones = [
            ('C', 1, 0), ('/', 1, 3),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('*', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('-', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('+', 4, 3),
            ('0', 5, 0), ('.', 5, 1), ('=', 5, 2)
        ]

        # Contenedor para la cuadrícula de botones
        cuadricula = tk.Frame(window, bg="#202020")
        cuadricula.pack(expand=True, fill="both")

        # Configurar proporciones de las filas y columnas
        for i in range(6):
            cuadricula.rowconfigure(i, weight=1)
        for i in range(4):
            cuadricula.columnconfigure(i, weight=1)

        # Crear y posicionar los botones
        for (texto, fila, columna) in botones:
            # Estilo visual básico según el tipo de botón
            color_bg = "#3b3b3b" if texto.isdigit() or texto == '.' else "#f3801e" if texto in ['/', '*', '-', '+', '='] else "#505050"
            color_fg = "#ffffff"

            # Modificación especial para el botón '=' (ocupa más espacio)
            columnspan = 2 if texto == '=' else 1

            btn = tk.Button(cuadricula, text=texto, font=("Arial", 18), bd=0, bg=color_bg, fg=color_fg,
                            command=lambda t=texto: self.al_presionar(t))
            btn.grid(row=fila, column=columna, columnspan=columnspan, sticky="nsew", padx=2, pady=2)

    def al_presionar(self, tecla):
        if tecla == 'C':
            self.ecuacion = ""
        elif tecla == '=':
            try:
                # Evalúa de forma segura la expresión matemática
                self.ecuacion = str(eval(self.ecuacion))
            except:
                self.ecuacion = "Error"
        else:
            # Evita acumular texto si hay un error en pantalla
            if self.ecuacion == "Error":
                self.ecuacion = ""
            self.ecuacion += str(tecla)
        
        # Actualiza el texto visible en la pantalla
        self.pantalla.delete(0, tk.END)
        self.pantalla.insert(0, self.ecuacion)

# Arrancar la aplicación
window = tk.Tk()
objeto = Calculadora(window)
window.mainloop()
