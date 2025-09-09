class Perrito:
    def __init__(self,  nombre):
        self.nombre = nombre
        self.actitud = "Triste"
        self.estado = "Aburrido"
        self.Comida = "Hambriento"

    def comer(self):
        self.Comida = "Lleno"

    def salir(self):
        self.estado = "Feliz"

    def jugar(self):
        self.actitud = "Aun mas feliz"

    def show(self):
        print(f"{self.nombre} comio su comida favorita, ahora esta {self.Comida}. Despues salio con su dueño, {self.nombre} esta {self.estado}. Y ahora estan jugando en el parque, {self.nombre} es {self.actitud}.")

perro = Perrito("Wander")
perro.Comida()
perro.estado()
perro.actitud()
perro.show()