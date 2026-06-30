import time
import sys

NOMBRE = "Sargento Rex"

SALUDOS = [
    "en guardia", "de pie", "firmes", "atención", "marchando",
    "hola", "buenas", "saludos"
]

DESPEDIDAS = [
    "adios", "adiós", "hasta luego", "me voy", "salir", "exit", "quit"
]

def imprimir_lento(texto, delay=0.03):
    for char in texto:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def es_saludo(frase):
    frase_lower = frase.lower()
    return any(s in frase_lower for s in SALUDOS)

def es_despedida(frase):
    frase_lower = frase.lower()
    return any(d in frase_lower for d in DESPEDIDAS)

def respuesta_soldado(frase):
    if es_despedida(frase):
        return None  # señal para salir

    if es_saludo(frase):
        return f"¡{NOMBRE} al habla! ¡A sus órdenes!"

    # El soldado repite la frase con estilo militar
    frase_upper = frase.upper()
    return f"¡{NOMBRE} recibido! Repitiendo: «{frase_upper}» ¡A sus órdenes!"

def main():
    print("=" * 50)
    imprimir_lento(f"  SOLDADO INTERACTIVO — {NOMBRE}")
    print("=" * 50)
    imprimir_lento(f"\n¡Atención! Soy el {NOMBRE}.")
    imprimir_lento("Dígame lo que quiera y lo repetiré.")
    imprimir_lento("Escriba 'adios' para terminar.\n")
    print("-" * 50)

    while True:
        try:
            entrada = input("\nTú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            imprimir_lento(f"\n{NOMBRE}: ¡Misión cumplida! ¡Retirándome!")
            break

        if not entrada:
            imprimir_lento(f"{NOMBRE}: ¡No he escuchado nada, soldado!")
            continue

        respuesta = respuesta_soldado(entrada)

        if respuesta is None:
            imprimir_lento(f"\n{NOMBRE}: ¡Hasta la próxima, soldado! ¡Firmes!")
            break

        imprimir_lento(f"{NOMBRE}: {respuesta}")

if __name__ == "__main__":
    main()
