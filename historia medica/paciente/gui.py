import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import Toplevel
from datetime import datetime, date
from tkcalendar import Calendar
from modelo.pacientedao import Persona, guardarDatoPaciente, editarDatoPaciente, listar, listarCondicion, eliminarPaciente


class Frame(tk.Frame):
    def __init__(self, root):
        super().__init__(root, width=1100, height=650)
        self.root = root
        self.pack()
        self.config(bg='#CDD8FF')
        self.idPersona = None
        self.idPersonaHistoria = None
        self.idHistoriaMedica = None
        self.idHistoriaMedicaEditar = None
        self.camposPaciente()
        self.deshabilitar()
        self.tablaPaciente()

    def camposPaciente(self):
        # ===========================
        # LABELS
        # ===========================
        self.lblNombre = tk.Label(self, text='Nombre: ')
        self.lblNombre.config(font=('ARIAl', 12, 'bold'), bg='#CDD8FF')
        self.lblNombre.grid(column=0, row=0, padx=9, pady=3)

        self.lblApePaterno = tk.Label(self, text='Apellido Paterno: ')
        self.lblApePaterno.config(font=('ARIAl', 12, 'bold'), bg='#CDD8FF')
        self.lblApePaterno.grid(column=0, row=1, padx=9, pady=3)

        self.lblApeMaterno = tk.Label(self, text='Apellido Materno: ')
        self.lblApeMaterno.config(font=('ARIAl', 12, 'bold'), bg='#CDD8FF')
        self.lblApeMaterno.grid(column=0, row=2, padx=9, pady=3)

        self.lblCedula = tk.Label(self, text='Cédula: ')
        self.lblCedula.config(font=('ARIAl', 12, 'bold'), bg='#CDD8FF')
        self.lblCedula.grid(column=0, row=3, padx=9, pady=3)

        self.lblFechNacimiento = tk.Label(self, text='Fecha Nacimiento: ')
        self.lblFechNacimiento.config(font=('ARIAl', 12, 'bold'), bg='#CDD8FF')
        self.lblFechNacimiento.grid(column=0, row=4, padx=9, pady=3)

        self.lblEdad = tk.Label(self, text='Edad: ')
        self.lblEdad.config(font=('ARIAl', 12, 'bold'), bg='#CDD8FF')
        self.lblEdad.grid(column=0, row=5, padx=9, pady=3)

        self.lblAntecedentes = tk.Label(self, text='Antecedentes: ')
        self.lblAntecedentes.config(font=('ARIAl', 12, 'bold'), bg='#CDD8FF')
        self.lblAntecedentes.grid(column=0, row=6, padx=9, pady=3)

        self.lblCorreo = tk.Label(self, text='Correo: ')
        self.lblCorreo.config(font=('ARIAl', 12, 'bold'), bg='#CDD8FF')
        self.lblCorreo.grid(column=0, row=7, padx=9, pady=3)

        self.lblTelefono = tk.Label(self, text='Teléfono: ')
        self.lblTelefono.config(font=('ARIAl', 12, 'bold'), bg='#CDD8FF')
        self.lblTelefono.grid(column=0, row=8, padx=9, pady=3)

        self.lblSexo = tk.Label(self, text='Sexo: ')
        self.lblSexo.config(font=('ARIAl', 12, 'bold'), bg='#CDD8FF')
        self.lblSexo.grid(column=0, row=9, padx=9, pady=3)

        self.lblDireccion = tk.Label(self, text='Dirección: ')
        self.lblDireccion.config(font=('ARIAl', 12, 'bold'), bg='#CDD8FF')
        self.lblDireccion.grid(column=0, row=10, padx=9, pady=3)

        # ===========================
        # ENTRYS
        # ===========================
        self.svNombre = tk.StringVar()
        self.entryNombre = tk.Entry(self, textvariable=self.svNombre)
        self.entryNombre.config(width=35, font=('ARIAL', 12))
        self.entryNombre.grid(column=1, row=0, padx=9, pady=3, columnspan=1)

        self.svApePaterno = tk.StringVar()
        self.entryApePaterno = tk.Entry(self, textvariable=self.svApePaterno)
        self.entryApePaterno.config(width=35, font=('ARIAL', 12))
        self.entryApePaterno.grid(column=1, row=1, padx=9, pady=3, columnspan=1)

        self.svApeMaterno = tk.StringVar()
        self.entryApeMaterno = tk.Entry(self, textvariable=self.svApeMaterno)
        self.entryApeMaterno.config(width=35, font=('ARIAL', 12))
        self.entryApeMaterno.grid(column=1, row=2, padx=9, pady=3, columnspan=1)

        self.svCedula = tk.StringVar()
        self.entryCedula = tk.Entry(self, textvariable=self.svCedula)
        self.entryCedula.config(width=35, font=('ARIAL', 12))
        self.entryCedula.grid(column=1, row=3, padx=9, pady=3, columnspan=1)

        self.svFecNacimiento = tk.StringVar()
        self.entryFecNacimiento = tk.Entry(self, textvariable=self.svFecNacimiento)
        self.entryFecNacimiento.config(width=35, font=('ARIAL', 12))
        self.entryFecNacimiento.grid(column=1, row=4, padx=9, pady=3, columnspan=1)

        self.svEdad = tk.StringVar()
        self.entryEdad = tk.Entry(self, textvariable=self.svEdad)
        self.entryEdad.config(width=35, font=('ARIAL', 12))
        self.entryEdad.grid(column=1, row=5, padx=9, pady=3, columnspan=1)

        self.svAntecentes = tk.StringVar()
        self.entryAntecedentes = tk.Entry(self, textvariable=self.svAntecentes)
        self.entryAntecedentes.config(width=35, font=('ARIAL', 12))
        self.entryAntecedentes.grid(column=1, row=6, padx=9, pady=3, columnspan=1)

        self.svCorreo = tk.StringVar()
        self.entryCorreo = tk.Entry(self, textvariable=self.svCorreo)
        self.entryCorreo.config(width=35, font=('ARIAL', 12))
        self.entryCorreo.grid(column=1, row=7, padx=9, pady=3, columnspan=1)

        self.svTelefono = tk.StringVar()
        self.entryTelefono = tk.Entry(self, textvariable=self.svTelefono)
        self.entryTelefono.config(width=35, font=('ARIAL', 12))
        self.entryTelefono.grid(column=1, row=8, padx=9, pady=3, columnspan=1)

        self.svSexo = tk.StringVar()
        self.entrySexo = tk.Entry(self, textvariable=self.svSexo)
        self.entrySexo.config(width=35, font=('ARIAL', 12))
        self.entrySexo.grid(column=1, row=9, padx=9, pady=3, columnspan=1)

        self.svDireccion = tk.StringVar()
        self.entryDireccion = tk.Entry(self, textvariable=self.svDireccion)
        self.entryDireccion.config(width=35, font=('ARIAL', 12))
        self.entryDireccion.grid(column=1, row=10, padx=9, pady=3, columnspan=1)

        # ===========================
        # BOTONES SUPERIORES
        # ===========================
        self.btnNuevo = tk.Button(self, text='Nuevo', command=self.habilitar)
        self.btnNuevo.config(
            width=18,
            font=('ARIAL', 11, 'bold'),
            fg='#DAD5D6',
            bg='#158645',
            cursor='hand2',
            activebackground='#35BD6F'
        )
        self.btnNuevo.grid(column=0, row=11, padx=6, pady=8)

        self.btnGuardar = tk.Button(self, text='Guardar', command=self.guardarPaciente)
        self.btnGuardar.config(
            width=18,
            font=('ARIAL', 11, 'bold'),
            fg='#DAD5D6',
            bg='#000000',
            cursor='hand2',
            activebackground='#5F5F5F'
        )
        self.btnGuardar.grid(column=1, row=11, padx=6, pady=8)

        self.btnCancelar = tk.Button(self, text='Cancelar', command=self.deshabilitar)
        self.btnCancelar.config(
            width=18,
            font=('ARIAL', 11, 'bold'),
            fg='#DAD5D6',
            bg='#B00000',
            cursor='hand2',
            activebackground='#D27C7C'
        )
        self.btnCancelar.grid(column=2, row=11, padx=6, pady=8)

        # ===========================
        # BUSCADOR
        # ===========================
        self.lblBuscarCedula = tk.Label(self, text='Buscar Cédula: ')
        self.lblBuscarCedula.config(font=('ARIAL', 11, 'bold'), bg='#CDD8FF')
        self.lblBuscarCedula.grid(column=2, row=2, padx=9, pady=3, sticky="e")

        self.lblBuscarApellido = tk.Label(self, text='Buscar Apellido: ')
        self.lblBuscarApellido.config(font=('ARIAL', 11, 'bold'), bg='#CDD8FF')
        self.lblBuscarApellido.grid(column=2, row=3, padx=9, pady=3, sticky="e")

        self.svBuscarCedula = tk.StringVar()
        self.entryBuscarCedula = tk.Entry(self, textvariable=self.svBuscarCedula)
        self.entryBuscarCedula.config(width=18, font=('ARIAL', 11))
        self.entryBuscarCedula.grid(column=3, row=2, padx=9, pady=3, sticky="w")

        self.svBuscarApellido = tk.StringVar()
        self.entryBuscarApellido = tk.Entry(self, textvariable=self.svBuscarApellido)
        self.entryBuscarApellido.config(width=18, font=('ARIAL', 11))
        self.entryBuscarApellido.grid(column=3, row=3, padx=9, pady=3, sticky="w")

        self.btnBuscarCondicion = tk.Button(self, text='Buscar', command=self.buscarCondicion)
        self.btnBuscarCondicion.config(
            width=14,
            font=('ARIAL', 10, 'bold'),
            fg='#DAD5D6',
            bg='#00396F',
            cursor='hand2',
            activebackground='#5B8DBD'
        )
        self.btnBuscarCondicion.grid(column=2, row=4, padx=9, pady=6, sticky="e")

        self.btnLimpiarBuscador = tk.Button(self, text='Limpiar', command=self.limpiarBuscador)
        self.btnLimpiarBuscador.config(
            width=14,
            font=('ARIAL', 10, 'bold'),
            fg='#DAD5D6',
            bg='#120061',
            cursor='hand2',
            activebackground='#7C6DC1'
        )
        self.btnLimpiarBuscador.grid(column=3, row=4, padx=9, pady=6, sticky="w")

        # ===========================
        # BOTÓN CALENDARIO
        # ===========================
        self.btnCalendario = tk.Button(self, text='📅 Calendario', command=self.vistaCalendario)
        self.btnCalendario.config(
            width=14,
            font=('ARIAL', 10, 'bold'),
            fg='#DAD5D6',
            bg='#53005B',
            cursor='hand2',
            activebackground='#C774CF'
        )
        self.btnCalendario.grid(column=2, row=6, padx=9, pady=6, sticky="e")

    # ===========================
    # FUNCIONES DEL BUSCADOR
    # ===========================
    def limpiarBuscador(self):
        self.svBuscarApellido.set('')
        self.svBuscarCedula.set('')
        self.tablaPaciente()

    def buscarCondicion(self):
        if len(self.svBuscarCedula.get()) > 0 or len(self.svBuscarApellido.get()) > 0:
            where = "WHERE 1=1"
            if len(self.svBuscarCedula.get()) > 0:
                where = "WHERE cedula = '" + self.svBuscarCedula.get() + "'"
            if len(self.svBuscarApellido.get()) > 0:
                where = "WHERE apellidoPaterno LIKE '" + self.svBuscarApellido.get() + "%' AND activo = 1"
            self.tablaPaciente(where)
        else:
            self.tablaPaciente()

    # ===========================
    # FUNCIONES DEL CALENDARIO
    # ===========================
    def vistaCalendario(self):
        self.topCalendario = Toplevel()
        self.topCalendario.title("FECHA NACIMIENTO")
        self.topCalendario.resizable(0, 0)
        self.topCalendario.config(bg='#CDD8FF')

        self.svCalendario = StringVar()
        self.svCalendario.set("01-01-2000")  # 👈 Agregar esta línea
        self.calendar = Calendar(
            self.topCalendario,
            selectmode='day',
            year=1990,
            month=1,
            day=1,
            locale='es_US',
            bg='#777777',
            fg='#FFFFFF',
            headersbackground='#B6DDFE',
            textvariable=self.svCalendario,
            cursor='hand2',
            date_pattern='dd-mm-Y'
        )
        self.calendar.pack(pady=22)
        self.calendar.grid(row=1, column=0)

        self.svCalendario.trace('w', self.enviarFecha)

    def enviarFecha(self, *args):
        self.svFecNacimiento.set(self.svCalendario.get())
        if len(self.calendar.get_date()) > 1:
            self.svCalendario.trace('w', self.calcularEdad)

    def calcularEdad(self, *args):
        self.fechaActual = date.today()
        self.date1 = self.calendar.get_date()
        self.conver = datetime.strptime(self.date1, "%d-%m-%Y")

        self.resul = self.fechaActual.year - self.conver.year
        self.resul -= ((self.fechaActual.month, self.fechaActual.day) <
                       (self.conver.month, self.conver.day))
        self.svEdad.set(self.resul)

    # ===========================
    # FUNCIONES PRINCIPALES
    # ===========================
    def habilitar(self):
        self.svNombre.set('')
        self.svApePaterno.set('')
        self.svApeMaterno.set('')
        self.svCedula.set('')
        self.svFecNacimiento.set('')
        self.svEdad.set('')
        self.svAntecentes.set('')
        self.svCorreo.set('')
        self.svTelefono.set('')
        self.svSexo.set('')
        self.svDireccion.set('')

        self.entryNombre.config(state='normal')
        self.entryApePaterno.config(state='normal')
        self.entryApeMaterno.config(state='normal')
        self.entryCedula.config(state='normal')
        self.entryFecNacimiento.config(state='normal')
        self.entryEdad.config(state='normal')
        self.entryAntecedentes.config(state='normal')
        self.entryCorreo.config(state='normal')
        self.entryTelefono.config(state='normal')
        self.entrySexo.config(state='normal')
        self.entryDireccion.config(state='normal')

        self.btnGuardar.config(state='normal')
        self.btnCancelar.config(state='normal')
        self.btnCalendario.config(state='normal')

    def deshabilitar(self):
        self.idPersona = None
        self.svNombre.set('')
        self.svApePaterno.set('')
        self.svApeMaterno.set('')
        self.svCedula.set('')
        self.svFecNacimiento.set('')
        self.svEdad.set('')
        self.svAntecentes.set('')
        self.svCorreo.set('')
        self.svTelefono.set('')
        self.svSexo.set('')
        self.svDireccion.set('')

        self.entryNombre.config(state='disabled')
        self.entryApePaterno.config(state='disabled')
        self.entryApeMaterno.config(state='disabled')
        self.entryCedula.config(state='disabled')
        self.entryFecNacimiento.config(state='disabled')
        self.entryEdad.config(state='disabled')
        self.entryAntecedentes.config(state='disabled')
        self.entryCorreo.config(state='disabled')
        self.entryTelefono.config(state='disabled')
        self.entrySexo.config(state='disabled')
        self.entryDireccion.config(state='disabled')

        self.btnGuardar.config(state='disabled')
        self.btnCancelar.config(state='disabled')
        self.btnCalendario.config(state='disabled')

    def guardarPaciente(self):
        persona = Persona(
            self.svNombre.get(),
            self.svApePaterno.get(),
            self.svApeMaterno.get(),
            self.svCedula.get(),
            self.svFecNacimiento.get(),
            self.svEdad.get(),
            self.svAntecentes.get(),
            self.svCorreo.get(),
            self.svTelefono.get(),
            self.svSexo.get(),
            self.svDireccion.get()
        )

        if self.idPersona is None:
            guardarDatoPaciente(persona)
        else:
            editarDatoPaciente(persona, self.idPersona)

        self.deshabilitar()
        self.tablaPaciente()

    def tablaPaciente(self, where=""):
        if len(where) > 0:
            self.listaPersona = listarCondicion(where)
        else:
            self.listaPersona = listar()

        self.tabla = ttk.Treeview(
            self,
            columns=(
                'Nombre', 'APaterno', 'AMaterno', 'Cedula',
                'FNacimiento', 'Edad', 'Antecedentes',
                'Correo', 'Telefono', 'Sexo', 'Direccion'
            ),
            height=5
        )

        self.tabla.grid(column=0, row=12, columnspan=4, padx=8, pady=8)

        # Scroll Vertical
        self.scroll = ttk.Scrollbar(self, orient="vertical", command=self.tabla.yview)
        self.scroll.grid(row=12, column=4, sticky="ns")
        self.tabla.configure(yscrollcommand=self.scroll.set)

        # Scroll Horizontal
        self.scrollH = ttk.Scrollbar(self, orient="horizontal", command=self.tabla.xview)
        self.scrollH.grid(row=13, column=0, columnspan=4, sticky="ew", padx=8)
        self.tabla.configure(xscrollcommand=self.scrollH.set)

        self.tabla.tag_configure('evenrow', background='#C5EAFE')

        # ENCABEZADOS
        self.tabla.heading('#0', text='ID')
        self.tabla.heading('#1', text='Nombre')
        self.tabla.heading('#2', text='Ap. Paterno')
        self.tabla.heading('#3', text='Ap. Materno')
        self.tabla.heading('#4', text='Cédula')
        self.tabla.heading('#5', text='F. Nacimiento')
        self.tabla.heading('#6', text='Edad')
        self.tabla.heading('#7', text='Antecedentes')
        self.tabla.heading('#8', text='Correo')
        self.tabla.heading('#9', text='Teléfono')
        self.tabla.heading('#10', text='Sexo')
        self.tabla.heading('#11', text='Dirección')

        # TAMAÑO DE COLUMNAS
        self.tabla.column("#0", width=25, anchor="center")
        self.tabla.column("#1", width=100)
        self.tabla.column("#2", width=90)
        self.tabla.column("#3", width=90)
        self.tabla.column("#4", width=100)
        self.tabla.column("#5", width=80)
        self.tabla.column("#6", width=35, anchor="center")
        self.tabla.column("#7", width=120)
        self.tabla.column("#8", width=160)
        self.tabla.column("#9", width=90)
        self.tabla.column("#10", width=20, anchor="center")
        self.tabla.column("#11", width=170)

        # INSERTAR DATOS
        for p in self.listaPersona:
            self.tabla.insert(
                "",
                "end",
                text=p.idPersona,
                values=(
                    p.nombre,
                    p.apellidoPaterno,
                    p.apellidoMaterno,
                    p.cedula,
                    p.fechaNacimiento,
                    p.edad,
                    p.antecedentes,
                    p.correo,
                    p.telefono,
                    p.sexo,
                    p.direccion
                ),
                tags=("evenrow",)
            )

        # BOTONES DE ACCIÓN
        self.btnEditarPaciente = tk.Button(self, text='Editar Paciente', command=self.editarPaciente)
        self.btnEditarPaciente.config(
            width=18,
            font=('ARIAL', 10, 'bold'),
            fg='#DAD5D6',
            bg='#1E0075',
            activebackground='#9379E0',
            cursor='hand2'
        )
        self.btnEditarPaciente.grid(row=13, column=0, padx=10, pady=5)

        self.btnEliminarPaciente = tk.Button(self, text='Eliminar Paciente', command=self.eliminarDatoPaciente)
        self.btnEliminarPaciente.config(
            width=18,
            font=('ARIAL', 10, 'bold'),
            fg='#DAD5D6',
            bg='#8A0000',
            activebackground='#D58A8A',
            cursor='hand2'
        )
        self.btnEliminarPaciente.grid(row=13, column=1, padx=10, pady=5)

        self.btnHistorialPaciente = tk.Button(self, text='Historial Paciente', command=self.historiaMedica)
        self.btnHistorialPaciente.config(
            width=18,
            font=('ARIAL', 10, 'bold'),
            fg='#DAD5D6',
            bg='#007C79',
            activebackground='#99F2F0',
            cursor='hand2'
        )
        self.btnHistorialPaciente.grid(row=13, column=2, padx=10, pady=5)

        self.btnSalir = tk.Button(self, text='Salir', command=self.root.destroy)
        self.btnSalir.config(
            width=18,
            font=('ARIAL', 10, 'bold'),
            fg='#DAD5D6',
            bg='#000000',
            activebackground='#5E5E5E',
            cursor='hand2'
        )
        self.btnSalir.grid(row=13, column=3, padx=10, pady=5)

        self.tabla.bind("<ButtonRelease-1>", self.seleccionarPaciente)

    def seleccionarPaciente(self, event):
        try:
            item_seleccionado = self.tabla.selection()
            if not item_seleccionado:
                return

            item = item_seleccionado[0]
            self.idPersona = self.tabla.item(item)['text']
            valores = self.tabla.item(item)['values']

            self.habilitar()
            self.svNombre.set(valores[0])
            self.svApePaterno.set(valores[1])
            self.svApeMaterno.set(valores[2])
            self.svCedula.set(valores[3])
            self.svFecNacimiento.set(valores[4])
            self.svEdad.set(valores[5])
            self.svAntecentes.set(valores[6])
            self.svCorreo.set(valores[7])
            self.svTelefono.set(valores[8])
            self.svSexo.set(valores[9])
            self.svDireccion.set(valores[10])

            self.btnEditarPaciente.config(state='normal')
            self.btnEliminarPaciente.config(state='normal')
            self.btnHistorialPaciente.config(state='normal')
        except Exception as e:
            print(f"Error al seleccionar: {e}")

    def editarPaciente(self):
        try:
            self.idPersona = self.tabla.item(self.tabla.selection())['text']
            valores = self.tabla.item(self.tabla.selection())['values']

            self.habilitar()
            self.svNombre.set(valores[0])
            self.svApePaterno.set(valores[1])
            self.svApeMaterno.set(valores[2])
            self.svCedula.set(valores[3])
            self.svFecNacimiento.set(valores[4])
            self.svEdad.set(valores[5])
            self.svAntecentes.set(valores[6])
            self.svCorreo.set(valores[7])
            self.svTelefono.set(valores[8])
            self.svSexo.set(valores[9])
            self.svDireccion.set(valores[10])

            self.btnEditarPaciente.config(state='disabled')
            self.btnEliminarPaciente.config(state='disabled')
            self.btnHistorialPaciente.config(state='disabled')
        except Exception:
            title = 'Editar Paciente'
            mensaje = 'Seleccione un paciente para editar.'
            messagebox.showerror(title, mensaje)

    def eliminarDatoPaciente(self):
        try:
            self.idPersona = self.tabla.item(self.tabla.selection())['text']
            eliminarPaciente(self.idPersona)
            self.tablaPaciente()
            self.idPersona = None
        except Exception:
            title = 'Eliminar Paciente'
            mensaje = 'No se pudo eliminar paciente'
            messagebox.showinfo(title, mensaje)

    def historiaMedica(self):
        if self.idPersona:
            print(f"Abriendo historial clínico para el Paciente ID: {self.idPersona}")
            messagebox.showinfo('Historial Médico', f'Abriendo historial para el paciente ID: {self.idPersona}')
        else:
            messagebox.showwarning('Historial Médico', 'Seleccione un paciente primero')