class Perrito:
    def __init__(self, nombre):
        self.nombre = nombre
        self.actitud = "Triste"
        self.estado = "Aburrido"
        self.Comida = "Hambriento"

    def comer(self):
        self.Comida = "lleno"

    def salir(self):
        self.estado = "Feliz"

    def jugar(self):
        self.actitud = "Aun más feliz"

    def show(self):
        print(f"{self.nombre} comió su comida favorita, ahora está {self.Comida}. "
              f"Después salió con su dueño, {self.nombre} está {self.estado}. "
              f"Y ahora están jugando en el parque, {self.nombre} es {self.actitud}.")

perro = Perrito("Wander")
perro.comer()
perro.salir()
perro.jugar()
perro.show()
