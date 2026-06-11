from tkinter import messagebox

#############################################################################
# Messages
#############################################################################
def message_exito(ruta_salida):
    messagebox.showinfo(
        "Éxito",
        f"QR guardado en:\n{ruta_salida}"
    )

def message_error():
    messagebox.showerror(
        "Error",
        "Debe ingresar la URL"
    )