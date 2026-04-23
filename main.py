import keyboard

print("Registrando teclas... Presiona ESC para salir")

def registrar(evento):
    print(f"Tecla: {evento.name} - Tipo: {evento.event_type}")

keyboard.hook(registrar)
keyboard.wait('esc')