personas = ["Jose", "Maria", "Juan", "Karla"]

materias = ["Matematicas", "Programacion", "Ciencias"]

grupos = ["A", "B"]



alumnos = ["Jose", "Maria", "Karla"]

maestros = ["Juan"]

cursa = [("Jose", "Matematicas"), 
        ("Karla", "Programacion"), 
        ("Maria", "Ciencias")]

imparte = [("Juan", "Matematicas")]


def consultar_alumno(persona):
    return persona in alumnos

def consultar_maestro(persona):
    return persona in maestros

def consultar_materia(materia):
    return materia in materias

def consultar_cursa(persona, materia):
    return (persona, materia) in cursa

def consultar_imparte(maestro, materia):
    return (maestro, materia) in imparte



print("----CONSULTAS----\n")

print("----PREDICADOS ALUMNOS----\n")
print("Jose es alumno?")
print(consultar_alumno("Jose"))

print("Juan es alumno?")
print(consultar_alumno("Juan"))

print("\n----PREDICADOS MAESTROS----\n")
print("juan es maestro?")
print(consultar_maestro("Juan"))

print("Maria es maestro?")
print(consultar_maestro("Maria"))

print("\n----PREDICADOS MATERIAS----\n")
print("Matematicas es materia?")
print(consultar_materia("Matematicas"))

print("Historia es materia?")
print(consultar_materia("Historia"))

print("\n----PREDICADOS CURSA----\n")
print("Jose cursa Matematicas?")
print(consultar_cursa("Jose", "Matematicas"))

print("Jose cursa Programacion?")
print(consultar_cursa("Jose", "Programacion"))

print("\n----PREDICADOS IMPARTE----\n")
print("Juan imparte Matematicas?")
print(consultar_imparte("Juan", "Matematicas"))

print("Juan imparte Programacion?")
print(consultar_imparte("Juan", "Programacion"))

#----REGLAS----
def alumno_cursa_materia(persona, materia):
    return (consultar_alumno(persona) and
            consultar_cursa(persona, materia))

def maestro_imparte_materia(maestro, materia):
    return (consultar_maestro(maestro) and 
            consultar_imparte(maestro, materia))

def cursa_materia(persona, materia):
    return (consultar_alumno(persona) and 
            consultar_materia(materia) and
            consultar_cursa(persona, materia))

def imparte_materia(maestro, materia):
    return (consultar_maestro(maestro) and 
            consultar_materia(materia) and
            consultar_imparte(maestro, materia))

def alumno_cursa_materia(persona, materia):
    return ( consultar_alumno(persona) and
            consultar_materia(materia) and
            consultar_cursa(persona, materia))


print("\n----CONSULTAS DE LAS REGLAS----\n")

print("Regla 1:")
print("¿Jose es alumno y cursa Matematicas?")
print(alumno_cursa_materia("Jose", "Matematicas"))


# Regla 2
print("\nRegla 2:")
print("¿Juan es maestro e imparte Matematicas?")
print(maestro_imparte_materia("Juan", "Matematicas"))


# Regla 3
print("\nRegla 3:")
print("¿Karla es alumna y cursa una materia llamada Programacion?")
print(cursa_materia("Karla", "Programacion"))


# Regla 4
print("\nRegla 4:")
print("¿Juan es maestro e imparte una materia llamada Matematicas?")
print(imparte_materia("Juan", "Matematicas"))


# Regla 5
print("\nRegla 5:")
print("¿Maria es alumna y cursa la materia Ciencias?")
print(alumno_cursa_materia("Maria", "Ciencias"))