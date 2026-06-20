from openpyxl import Workbook
from app.core.excel_importer import inspeccionar_excel


def test_importador_excel_basico(tmp_path):
    libro=Workbook(); perfil=libro.active; perfil.title="01_Perfil_Financiero"
    perfil.append(["Edad",33]); perfil.append(["Ingreso neto mensual",1710])
    inmuebles=libro.create_sheet("04_Inmuebles"); inmuebles.append([]); inmuebles.append([]); inmuebles.append([])
    inmuebles.append(["ID",None,"Casa prueba","Burgos","Casa",50000,90,3,1,"Bueno",80,45000,"Vigilar"])
    ruta=tmp_path/"atlas.xlsx"; libro.save(ruta)
    resultado=inspeccionar_excel(ruta)
    assert resultado.perfil["edad"] == 33
    assert resultado.inmuebles[0]["precio_anuncio"] == 50000
