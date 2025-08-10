class Tarea:
    contador = 1# Se inicializa una vez para numerar cada tarea automáticamente

    def __init__(self, descripcion, fecha_limite):
        self.descripcion = descripcion
        self.fecha_limite = fecha_limite
        self.estado = "pendiente"
        self.__id_tarea = Tarea.contador
        Tarea.contador += 1 # Toma el valor del contador como ID único y lo incrementa para la siguiente tarea.

    def marcar_completada(self):
        self.estado = "completada" # cambia el estado a completada
        print(f"Tarea '{self.descripcion}' marcada como completada.")

    def esta_pendiente(self):
        return self.estado == "pendiente" # Devuelve True si la tarea aún no se completó.

    def __str__(self):#  Retorna una representación clara de la tarea con todos sus datos.
        return f"Tarea #{self.__id_tarea}: {self.descripcion} (Fecha Límite: {self.fecha_limite}, Estado: {self.estado})"
    
class GestorTareas: # Administra una lista de tareas:
    def __init__(self): 
        self.tareas = []  #lista vacía donde se almacenarán las tareas.

    def agregar_tarea(self, tarea):
        if isinstance(tarea, Tarea):
            self.tareas.append(tarea) #reciba un objeto Tarea y lo añada a la lista interna del gestor.
            print(f" Agrega {tarea.descripcion}")
        else:
            print(" Agregar objetos de tipo Tarea.")

    def listar_todas_tareas(self): 
        if not self.tareas: #Si no hay tareas, avisa.
            print("No hay tareas registradas.")
        else:
            print("Lista de todas las tareas:")
            for tarea in self.tareas:
                print(f"- {tarea.descripcion} | Estado: {tarea.obtener_estado()}")
# Aqui estoy creando el objeto         
gestor = GestorTareas()

# Crear tareas
t1 = Tarea("Estudiar para examen", "2025-07-24")
t2 = Tarea("Subir proyecto a GitHub", "2025-07-25")

# Agregar tareas
gestor.agregar_tarea(t1)
gestor.agregar_tarea(t2)

