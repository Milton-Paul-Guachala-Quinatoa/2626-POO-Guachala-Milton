class Auto:
    def __init__(self, marca, color, velocidad):
        self.marca = marca
        self.color = color
        self.velocidad = velocidad
    
    def acelerar(self, cantidad):
        self.velocidad = self.velocidad + cantidad
        print(self.marca + " aceleró a " + str(self.velocidad) + " km/h")
    
    def frenar(self):
        self.velocidad = 0
        print(self.marca + " frenó")


# Objeto 1
auto1 = Auto("Toyota", "rojo", 0)

# Objeto 2
auto2 = Auto("Honda", "azul", 0)

# Usar los métodos
print("Auto 1: " + auto1.marca + " de color " + auto1.color)
print("Auto 2: " + auto2.marca + " de color " + auto2.color)

auto1.acelerar(90)
auto1.frenar()

auto2.acelerar(40)
auto2.frenar()
