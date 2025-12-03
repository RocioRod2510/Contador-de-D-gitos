numero_str = input("Ingresa un número entero: ")
# Usamos len() en la representación de cadena para contar los caracteres
# y abs() para ignorar el signo negativo si existe.
num_abs_str = numero_str.lstrip('-') if numero_str.startswith('-') else numero_str
cantidad_digitos = len(num_abs_str)

print(f"El número tiene {cantidad_digitos} dígitos.")