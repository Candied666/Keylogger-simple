import keyboard

print("Registrando teclas... Presiona ESC para salir")

def registrar(evento):
    with open("logs.txt", "a", encoding="utf-8") as f:
        f.write(f"Tecla: {evento.name} - Tipo: {evento.event_type}\n")

keyboard.hook(registrar)
keyboard.wait('esc')
