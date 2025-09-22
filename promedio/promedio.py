calificacion1 = input("Dame la calificacion del 1er parcial: \n")
calificacion2 = input("Dame la calificacion del 2do parcial: \n") 
calificacion3 = input("Dame la calificacion del 3er parcial: \n")
promedio = (float(calificacion1) + float(calificacion2) + float(calificacion3)) / 3
print (f"El promedio total del semestre es: {promedio}")
if promedio >=7.0:
    print("Felicidades has aprovado el semestre 🥳")
else:
    print("Has reprobado el semestre 😭")
