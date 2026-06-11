from tkinter import colorchooser, filedialog, ttk

from PIL import ImageTk

from utils.validators import validar_url
from services.qr_service import crear_qr
from services.qr_service import generar_qr
from utils.messages import message_error

import tkinter as tk

# Generic QR color
center_color = "#000000"      # Negro
edge_color = "#000000"        # Negro
background_color = "#FFFFFF"  # Blanco

# Widgets
txt_url = None
txt_imagen = None
lbl_preview = None

btn_fondo = None
btn_edge = None
btn_center = None

#############################################################################
# Personalización
#############################################################################
def update_background():
    # Validar URL
    if not validar_url(txt_url.get()):
        message_error()
        return

    global background_color

    color = colorchooser.askcolor(
        title="Seleccionar color de fondo"
    )

    if color[1]:
        background_color = color[1]
        btn_fondo.config(bg=color[1])

    generar_preview()

def update_edge():
    # Validar URL
    if not validar_url(txt_url.get()):
        message_error()
        return

    global edge_color

    color = colorchooser.askcolor(
        title="Seleccionar color de borde"
    )

    if color[1]:
        edge_color = color[1]
        btn_edge.config(bg=color[1])

    generar_preview()

def update_center():
    # Validar URL
    if not validar_url(txt_url.get()):
        message_error()
        return

    global center_color

    color = colorchooser.askcolor(
        title="Seleccionar color centro"
    )

    if color[1]:
        center_color = color[1]
        btn_center.config(bg=color[1])

    generar_preview()

#############################################################################
# Buscar imagen PNG
#############################################################################
def seleccionar_imagen():
    # Validar URL
    if not validar_url(txt_url.get()):
        message_error()
        return

    archivo = filedialog.askopenfilename(
        title="Seleccionar imagen PNG",
        filetypes=[("PNG", "*.png")],
    )

    if archivo:
        txt_imagen.delete(0, tk.END) # limpiar
        txt_imagen.insert(0, archivo) # mostrar

        generar_preview()

#############################################################################
# Generar preview
#############################################################################
def generar_preview(event=None):

    if not validar_url(txt_url.get()):
        lbl_preview.config(image="", text="Preview")
        lbl_preview.image = None
        return

    img = crear_qr(txt_url.get(), txt_imagen.get(), center_color, edge_color, background_color)

    # Reducir tamaño para la vista previa
    preview = img.copy()
    preview.thumbnail((200, 200))

    # Convertir a formato Tkinter
    preview_tk = ImageTk.PhotoImage(preview)

    # Mostrar en el Label
    lbl_preview.config(image=preview_tk, text="")

    # Mantener referencia para evitar que desaparezca
    lbl_preview.image = preview_tk

#############################################################################
# Iniciar aplicación
#############################################################################
def iniciar_app():

    global txt_url
    global txt_imagen
    global lbl_preview

    global btn_fondo
    global btn_edge
    global btn_center

    root = tk.Tk()

    root.title("QR Generator")
    root.geometry("500x500")
    root.resizable(width=False, height=False)

    # label url
    lbl_url = tk.Label(root, text="URL:")
    lbl_url.pack(pady=(15, 5))

    # url
    txt_url = tk.Entry(root, width=50)
    txt_url.pack()

    # Evento url
    txt_url.bind("<KeyRelease>", generar_preview)

    # Label personalizacíon
    lbl_layout = tk.Label(root, text="Personalización:")
    lbl_layout.pack(pady=(15, 5))

    ##########################################################
    frame_color = tk.Frame(root)
    frame_color.pack()

    # Boton fondo
    btn_fondo = tk.Button(
        frame_color,
        text="Fondo",
        # bg=background_color,
        command=update_background
    )
    btn_fondo.pack(side=tk.LEFT)

    # Boton borde
    btn_edge = tk.Button(
        frame_color,
        text="Borde",
        # bg=edge_color,
        command=update_edge
    )
    btn_edge.pack(side=tk.LEFT)

    # Boton centro
    btn_center = tk.Button(
        frame_color,
        text="Centro",
        # bg=center_color,
        command=update_center
    )
    btn_center.pack(side=tk.LEFT)
    ##########################################################

    # label image
    lbl_imagen = tk.Label(root, text="Imagen PNG:")
    lbl_imagen.pack(pady=(15, 5))

    ##########################################################
    frame_img = tk.Frame(root)
    frame_img.pack()

    # url image
    txt_imagen = tk.Entry(frame_img, width=45)
    txt_imagen.pack(side=tk.LEFT, padx=5)

    # Boton buscar
    btn_buscar = ttk.Button(
        frame_img,
        text="Buscar",
        command=seleccionar_imagen
    )
    btn_buscar.pack(side=tk.LEFT)
    ##########################################################

    # Botón generar
    btn_generar = ttk.Button(
        root,
        text="Generar",
        width=20,
        command=lambda: generar_qr(txt_url.get())
    )
    btn_generar.pack(pady=20)

    # Vista previa
    lbl_preview = tk.Label(root, text="Preview")
    lbl_preview.pack(pady=10)

    root.mainloop()