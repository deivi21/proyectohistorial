import tkinter as tk
from paciente.gui import Frame

def main():
    root = tk.Tk()
    root.title('Sistema Web para la Gestión de Historiales Médicos')
    root.resizable(0,0)  # 👈 Evita que se redimensione
    # root.iconbitmap('img/clinica.ico')
    root.config(bg='#CDD8FF')  # ✅ Color de fondo
    # root.iconbitmap('img/clinica.ico')  # Si tienes icono


    frame = Frame(root)
    frame.mainloop()

if __name__ == '__main__':
    main()