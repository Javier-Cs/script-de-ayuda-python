import re
import shutil
from pathlib import Path
import xml.etree.ElementTree as ET


# ================= CONFIGURACIÓN =================
SOURCE_ROOT = Path(r"C:\Trabajo\CARPETAORDENADA\carpetafin de año")          # Carpeta origen

DEST_ROOT = Path(r"C:\Trabajo\CARPETAORDENADA\CARPETAORDENADA (2)\CARPETAORDENADA")       # Carpeta destino
# =================================================


SPANISH_MONTHS = {
    1: "enero", 2: "febrero", 3: "marzo", 4: "abril",
    5: "mayo", 6: "junio", 7: "julio", 8: "agosto",
    9: "septiembre", 10: "octubre", 11: "noviembre", 12: "diciembre",
}

CODDOC_MAP = {
    "01": "factura",
    "03": "liquidacioncompra",
    "04": "notadecredito",
    "05": "notadedebito",
    "06": "guiaremision",
    "07": "retencion",
}


# ================= FUNCIONES =================
def strip_ns(tag: str) -> str:
    """Elimina namespace del XML"""
    return tag.split("}", 1)[-1] if "}" in tag else tag


def find_first_text(root: ET.Element, tags: list[str]) -> str | None:
    """Devuelve el primer valor válido encontrado"""
    for el in root.iter():
        if strip_ns(el.tag) in tags:
            val = (el.text or "").strip()
            if val:
                return val
    return None


def mes_anio_en_letras(fecha: str) -> str | None:
    """01/12/2025 → diciembre2025"""
    m = re.match(r"\d{2}/(\d{2})/(\d{4})", fecha)
    if not m:
        return None

    mes = int(m.group(1))
    anio = m.group(2)
    return f"{SPANISH_MONTHS[mes]}{anio}"


def copiar_con_indice(origen: Path, destino: Path):
    """Evita sobrescritura de archivos"""
    final = destino
    i = 1
    while final.exists():
        final = destino.with_name(f"{destino.stem}({i}){destino.suffix}")
        i += 1
    shutil.copy2(origen, final)


# ================= PROCESO PRINCIPAL =================
def ordenar_xml_sri():
    print(" Iniciando ordenamiento de XML del SRI...\n")

    for xml_file in SOURCE_ROOT.rglob("*_sri.xml"):
        try:
            tree = ET.parse(xml_file)
            root = tree.getroot()

            identificacion = find_first_text(
                root,
                [
                    "identificacionComprador",
                    "identificacionSujetoRetenido",
                    "identificacionProveedor",
                    "identificacionDestinatario",
                ]
            )

            fecha = find_first_text(root, ["fechaEmision"])
            coddoc = find_first_text(root, ["codDoc"])

            if not identificacion or not fecha or not coddoc:
                print(f" Datos incompletos → {xml_file.name}")
                continue

            identificacion = re.sub(r"[^\w\-\.]", "_", identificacion)

            mes_anio = mes_anio_en_letras(fecha)
            if not mes_anio:
                print(f" Fecha inválida [{fecha}] → {xml_file.name}")
                continue

            tipo_doc = CODDOC_MAP.get(coddoc, f"coddoc_{coddoc}")

            destino_dir = DEST_ROOT / identificacion / mes_anio / tipo_doc
            destino_dir.mkdir(parents=True, exist_ok=True)

            copiar_con_indice(xml_file, destino_dir / xml_file.name)

            print(f"✔ {xml_file.name} → {destino_dir}")

        except Exception as e:
            print(f" ERROR {xml_file.name}: {e}")

    print("\n✅ Proceso finalizado.")


# ================= EJECUCIÓN =================
if __name__ == "__main__":
    ordenar_xml_sri()