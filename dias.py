def recomendacion_abrigo(llueve, hace_frio):
    # Escribe aquí tu código
    mensaje="No hace falta abrigo"
    if llueve or hace_frio:
        mensaje="Llevar abrigo"
    return mensaje

print(recomendacion_abrigo(True,False))
print(recomendacion_abrigo(False,False))
print(recomendacion_abrigo(True,False))