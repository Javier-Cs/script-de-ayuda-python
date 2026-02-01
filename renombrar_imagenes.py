import os
import shutil 

# ruta de carpeta origen de imagenes a renombrar
carpetaDeImagenes = r"C:\TrabajosHome\DataSetFinalMasletras\Dataset3\Z"

# ruta de carpeta destino de imagenes renombradas
carpetaImagenesDestino = r"C:\TrabajosHome\DataSetFinalMasletras\Dataset3"

# texto a incluir en el nombre de la imagen
textoAIncluir = "Z"

os.makedirs(carpetaImagenesDestino, exist_ok=True)


for archivo in os.listdir(carpetaDeImagenes):
    ruta_origen = os.path.join(carpetaDeImagenes, archivo)

    if os.path.isfile(ruta_origen):
        nombre, extencion = os.path.splitext(archivo)

        if extencion.lower() in [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".npm"]:
            nombre_nuevo = f"{nombre}{textoAIncluir}{extencion}"
            nueva_destino = os.path.join(carpetaImagenesDestino, nombre_nuevo)

            #os.rename(ruta_origen, nueva_destino)
            shutil.copy2(ruta_origen, nueva_destino)

            print("Renombrado:", archivo, "a", nombre_nuevo)