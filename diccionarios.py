#DICCIONARIOS: LLAVE - VALOR (KEY-VALUE)
persona = {
    "rut": 166666666,
    "nombre": "Elsa",
    "apellido": "Pato",
    "edad": 25,
    "altura": 1.65,
    "usa_lentes": True
}

print(persona) #ESTO NO ES BUENA PRÁCTICA
print( persona["rut"] )

#VAMOS A VER COMO RECORRER UN DICCIONARIO:
for x in persona:
    print(x) #EN ESTE CASO SOLO SE IMPRIMEN LAS LLAVES PORQUE X TIENE COMO VALOS LAS LLAVES

for x in persona: #X: ES LA LLAVE
    print( persona[x] )

for x in persona:
    print( x, " - ",persona[x] )

len(persona)