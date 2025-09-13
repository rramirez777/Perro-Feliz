# Perro feliz

El proyecto define una clase `Perrito` que modela el comportamiento de un perrito con distintos **atributos** y **métodos**, estos cambian el estado y/o actitud del perrito

---

## Clase `Perrito`

  # Atributos
  - `nombre`: Nombre del perrito.
  - `actitud`: Estado de ánimo (ej. *Triste*, *Aun más feliz*).
  - `estado`: Condición general (ej. *Aburrido*, *Feliz*).
  - `Comida`: Nivel de hambre (ej. *Hambriento*, *Lleno*).
  
  ### Métodos
  - `comer()`: Cambia `Comida` a **Lleno**.
  - `salir()`: Cambia `estado` a **Feliz**.
  - `jugar()`: Cambia `actitud` a **Aun más feliz**.
  - `show()`: Muestra un resumen del estado actual del perrito.

---

## 📝 Ejemplo de uso

  # Crear el objeto
    perro = Perrito("Wander")
  
  # Acciones
    perro.comer()   # Wander come → "Lleno"
    perro.salir()   # Wander sale con su dueño → "Feliz"
    perro.jugar()   # Wander juega en el parque → "Aun más feliz"
  
  # Mostrar estado final
    perro.show()
  
  ---
  # Resultado Esperado:
    Wander comió su comida favorita, ahora está Lleno. 
    Después salió con su dueño, Wander está Feliz. 
    Y ahora están jugando en el parque, Wander es Aun más feliz.
