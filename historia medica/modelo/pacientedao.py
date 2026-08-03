from .conexion import ConexionDB
from tkinter import messagebox

class Persona:
    def __init__(self, nombre, apellidoPaterno, apellidoMaterno, cedula, fechaNacimiento, edad, antecedentes, correo, telefono, sexo, direccion):
        self.idPersona = None
        self.nombre = nombre
        self.apellidoPaterno = apellidoPaterno
        self.apellidoMaterno = apellidoMaterno
        self.cedula = cedula
        self.fechaNacimiento = fechaNacimiento
        self.edad = edad
        self.antecedentes = antecedentes
        self.correo = correo
        self.telefono = telefono
        self.sexo = sexo
        self.direccion = direccion

    def __str__(self):
        return f'Persona[{self.nombre}, {self.apellidoPaterno}, {self.apellidoMaterno}, {self.cedula}, {self.fechaNacimiento}, {self.edad}, {self.antecedentes}, {self.correo}, {self.telefono}, {self.sexo}, {self.direccion}]'


def guardarDatoPaciente(persona):
    conexion = ConexionDB()
    sql = f"""INSERT INTO Persona (nombre, apellidoPaterno, apellidoMaterno,
            cedula, fechaNacimiento, edad, antecedentes, correo, telefono, activo, sexo, direccion) 
            VALUES (
            '{persona.nombre}','{persona.apellidoPaterno}','{persona.apellidoMaterno}',
            '{persona.cedula}','{persona.fechaNacimiento}',{persona.edad},'{persona.antecedentes}',
            '{persona.correo}','{persona.telefono}',1,'{persona.sexo}','{persona.direccion}')"""
    try:
        conexion.cursor.execute(sql)
        conexion.cerrarConexion()
        title = 'Registrar Paciente'
        mensaje = 'Paciente Registrado Exitosamente'
        messagebox.showinfo(title, mensaje)
    except Exception as e:
        print(f"ERROR AL GUARDAR: {e}")
        title = 'Registrar Paciente'
        mensaje = 'Error al registrar paciente'
        messagebox.showerror(title, mensaje)


def editarDatoPaciente(persona, idPersona):
    conexion = ConexionDB()
    sql = f"""UPDATE Persona SET 
            nombre = '{persona.nombre}', 
            apellidoPaterno = '{persona.apellidoPaterno}',
            apellidoMaterno = '{persona.apellidoMaterno}', 
            cedula = '{persona.cedula}', 
            fechaNacimiento = '{persona.fechaNacimiento}',
            edad = {persona.edad}, 
            antecedentes = '{persona.antecedentes}', 
            correo = '{persona.correo}', 
            telefono = '{persona.telefono}',
            sexo = '{persona.sexo}',
            direccion = '{persona.direccion}',
            activo = 1 
            WHERE idPersona = {idPersona}"""
    try:
        conexion.cursor.execute(sql)
        conexion.cerrarConexion()
        title = 'Editar Paciente'
        mensaje = 'Paciente Editado Exitosamente'
        messagebox.showinfo(title, mensaje)
    except Exception as e:
        print(f"ERROR AL EDITAR: {e}")
        title = 'Editar Paciente'
        mensaje = 'Error al editar paciente'
        messagebox.showerror(title, mensaje)


def listar():
    conexion = ConexionDB()
    listaPersona = []
    sql = 'SELECT * FROM Persona WHERE activo = 1'
    try:
        conexion.cursor.execute(sql)
        registros = conexion.cursor.fetchall()
        for p in registros:
            persona = Persona(
                nombre=p[1],
                apellidoPaterno=p[2],
                apellidoMaterno=p[3],
                cedula=p[4],
                fechaNacimiento=p[5],
                edad=p[6],
                antecedentes=p[7],
                correo=p[8],
                telefono=p[9],
                sexo=p[11],
                direccion=p[12]
            )
            persona.idPersona = p[0]
            listaPersona.append(persona)
        conexion.cerrarConexion()
    except Exception as e:
        print(f"Error al listar: {e}")
        title = 'Datos'
        mensaje = 'Registros no existen'
        messagebox.showwarning(title, mensaje)
    return listaPersona


def listarCondicion(where):
    conexion = ConexionDB()
    listaPersona = []
    sql = f'SELECT * FROM Persona {where}'
    try:
        conexion.cursor.execute(sql)
        registros = conexion.cursor.fetchall()
        for p in registros:
            persona = Persona(
                nombre=p[1],
                apellidoPaterno=p[2],
                apellidoMaterno=p[3],
                cedula=p[4],
                fechaNacimiento=p[5],
                edad=p[6],
                antecedentes=p[7],
                correo=p[8],
                telefono=p[9],
                sexo=p[11],
                direccion=p[12]
            )
            persona.idPersona = p[0]
            listaPersona.append(persona)
        conexion.cerrarConexion()
    except Exception as e:
        print(f"Error al filtrar: {e}")
        title = 'Datos'
        mensaje = 'Registros no existen'
        messagebox.showwarning(title, mensaje)
    return listaPersona


def eliminarPaciente(idPersona):
    conexion = ConexionDB()
    sql = f"UPDATE Persona SET activo = 0 WHERE idPersona = {idPersona}"
    try:
        conexion.cursor.execute(sql)
        conexion.cerrarConexion()
        title = 'Eliminar Paciente'
        mensaje = 'Paciente eliminado exitosamente'
        messagebox.showinfo(title, mensaje)
    except Exception as e:
        print(f"Error al eliminar: {e}")
        title = 'Eliminar Paciente'
        mensaje = 'Error al eliminar Paciente'
        messagebox.showerror(title, mensaje)