import os

#import datetime
from datetime import datetime

from utils.colors import hex_to_rgb
from utils.validators import validar_url
from utils.messages import message_error
from utils.messages import message_exito

import qrcode #pip install qrcode[pil]
from PIL import Image
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer
from qrcode.image.styles.colormasks import RadialGradiantColorMask

# QR image
img = None

#############################################################################
# Crear QR
#############################################################################
def crear_qr(
        txt_url,
        txt_imagen,
        center_color,
        edge_color,
        background_color):

    global img

    # Configuración del QR
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H
    )

    qr.add_data(txt_url)
    qr.make(fit=True)

    img = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=RoundedModuleDrawer(),
        color_mask=RadialGradiantColorMask(
            center_color=hex_to_rgb(center_color),
            edge_color=hex_to_rgb(edge_color),
            back_color=hex_to_rgb(background_color)
        )
    ).convert("RGBA")

    ruta_logo = txt_imagen

    if ruta_logo:

        logo = Image.open(ruta_logo).convert("RGBA")

        qr_width, qr_height = img.size

        logo_size = int(qr_width * 0.25)

        logo = logo.resize((logo_size, logo_size))

        x = (qr_width - logo_size) // 2
        y = (qr_height - logo_size) // 2

        img.paste(logo, (x, y), logo)

    return img

#############################################################################
# Generar QR
#############################################################################
def generar_qr(txt_url):
    # Validar URL
    if not validar_url(txt_url):
        message_error()
        return

    #img = crear_qr()
    global img

    # Ruta del escritorio
    escritorio = os.path.join(
        os.path.expanduser("~"),
        "Desktop"
    )

    # Nombre imagen
    nombre_imagen = os.path.splitext(
        os.path.basename(txt_url)
    )[0]

    # Fecha actual (full date)
    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Nombre archivo
    nombre_archivo = f"{nombre_imagen}_{fecha}.png"

    # Archivo final
    ruta_salida = os.path.join(
        escritorio,
        nombre_archivo
    )

    print(img)

    # Guardar
    img.save(ruta_salida)

    # message exito
    message_exito(ruta_salida)