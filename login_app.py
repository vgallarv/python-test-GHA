import tkinter as tk
from tkinter import messagebox

from auth import validar_credenciales


def main():
    ventana = tk.Tk()
    ventana.title("Login")
    ventana.geometry("320x220")
    ventana.resizable(False, False)

    frame = tk.Frame(ventana, padx=20, pady=20)
    frame.pack(expand=True, fill="both")

    tk.Label(frame, text="Iniciar sesión", font=("Segoe UI", 14, "bold")).grid(
        row=0, column=0, columnspan=2, pady=(0, 15)
    )

    tk.Label(frame, text="Usuario:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
    entry_usuario = tk.Entry(frame, width=22)
    entry_usuario.grid(row=1, column=1, pady=5)

    tk.Label(frame, text="Contraseña:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
    entry_contrasena = tk.Entry(frame, width=22, show="*")
    entry_contrasena.grid(row=2, column=1, pady=5)

    def iniciar_sesion():
        usuario = entry_usuario.get().strip()
        contrasena = entry_contrasena.get()

        if validar_credenciales(usuario, contrasena):
            messagebox.showinfo("Acceso concedido", f"Bienvenido, {usuario}!")
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos.")
            entry_contrasena.focus_set()
        entry_contrasena.delete(0, tk.END)

    tk.Button(frame, text="Entrar", width=15, command=iniciar_sesion).grid(
        row=3, column=0, columnspan=2, pady=(15, 0)
    )

    # Enter en el campo de contraseña también inicia sesión
    entry_contrasena.bind("<Return>", lambda event: iniciar_sesion())
    entry_usuario.focus_set()

    ventana.mainloop()


if __name__ == "__main__":
    main()
