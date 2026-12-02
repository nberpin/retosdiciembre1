def convertir_monedas(cantidad,tasa_cambio):
    prueba = cantidad/tasa_cambio
    return prueba


cantidad = 20

tasa_cambio = 7.4

euros = convertir_monedas(cantidad,tasa_cambio)
print(f"lo que vas a comprar son {round(euros,2)} euros")
print(f"{convertir_monedas(30,7)}")

