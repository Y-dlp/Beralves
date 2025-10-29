import tkinter as tk
import subprocess
import os
import signal
import sys

PID_FILE = "server.pid"

def start_server():
    if os.path.exists(PID_FILE):
        print("Servidor já parece estar rodando.")
        return

    if sys.platform == "win32":
        DETACHED_PROCESS = 0x00000008
        process = subprocess.Popen(
            ["python", "manage.py", "runserver"],
            creationflags=DETACHED_PROCESS
        )

    # Salvar o PID em arquivo
    with open(PID_FILE, "w") as f:
        f.write(str(process.pid))

    print(f"Servidor Django iniciado. PID = {process.pid}")

def stop_server():
    if not os.path.exists(PID_FILE):
        print("Nenhum servidor em execução.")
        return

    try:
        with open(PID_FILE, "r") as f:
            pid = int(f.read().strip())

        if sys.platform == "win32":
            os.kill(pid, signal.SIGTERM)
        else:
            os.killpg(os.getpgid(pid), signal.SIGTERM)

        print("Servidor Django encerrado.")
    except Exception as e:
        print("Erro ao encerrar:", e)
    finally:
        if os.path.exists(PID_FILE):
            os.remove(PID_FILE)

# Tkinter GUI
root = tk.Tk()
root.title("Controle do Servidor Django")

btn_start = tk.Button(root, text="Iniciar Servidor", command=start_server)
btn_start.pack(pady=10)

btn_stop = tk.Button(root, text="Parar Servidor", command=stop_server)
btn_stop.pack(pady=10)

root.mainloop()
