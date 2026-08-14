# 0. Diccionario con cada carácter plano y su equivalente encriptado
tabla_cifrado = {
    'a': '@', 'b': '8', 'c': '(', 'd': '|)', 'e': '3', 
    'f': '=#', 'g': '9', 'h': '#', 'i': '!', 'j': ']_', 
    'k': '|<', 'l': '1', 'm': '^^', 'n': '^/', 'o': '0', 
    'p': '|*', 'q': '(_,)', 'r': '2', 's': '$', 't': '+', 
    'u': '|_|', 'v': r'\/', 'w': r'\/\/', 'x': '><', 'y': '`/', 
    'z': '2%', ' ': '愛'
}

# 1. Mostrar mensaje de bienvenida
print("=== BIENVENIDO AL CRYPTO PROCESADOR DE TEXTO ===")

# 2. Solicitar al usuario que digite un texto plano desde el teclado
# 3. Guardar en una variable el mensaje digitado por el usuario
mensaje_plano = input("\nPor favor, digite el texto a encriptar: ")

# 4. Guardar en una lista el texto dividido en caracteres individuales
caracteres_individuales = list(mensaje_plano.lower())

# Nueva lista para almacenar los caracteres sustituidos
caracteres_encriptados = []

# 5. Verificamos si el carácter individual plano existe en el diccionario
for caracter in caracteres_individuales:
    if caracter in tabla_cifrado:
        # 5.1 Si existe, sustituye el carácter plano por el equivalente
        # y lo agregamos a la nueva lista
        caracteres_encriptados.append(tabla_cifrado[caracter])
    else:
        # Si el carácter no está en el diccionario (ej. mayúsculas especiales o símbolos),
        # se mantiene su valor original
        caracteres_encriptados.append(caracter)

# 6. Guardamos en una variable la unión de cada carácter individual (texto final cifrado)
texto_final_cifrado = "".join(caracteres_encriptados)

# 7. Mostramos en pantalla el mensaje final
print(f"\nEl texto encriptado es: {texto_final_cifrado}")