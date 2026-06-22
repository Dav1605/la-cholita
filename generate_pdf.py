import json
from jinja2 import Template
from xhtml2pdf import pisa

def formatear_precio(valor):
    # Formatea un número como CLP (ej: 2500 -> 2.500)
    return "{:,}".format(valor).replace(",", ".")

def generar_carta():
    print("Leyendo datos de productos...")
    with open('productos.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    print("Cargando plantilla HTML...")
    with open('template.html', 'r', encoding='utf-8') as f:
        template_html = f.read()

    print("Renderizando plantilla con datos...")
    template = Template(template_html)
    
    # Pasamos los datos Y la función explícitamente a la plantilla
    html_renderizado = template.render(
        categorias=data['categorias'],
        formatear_precio=formatear_precio
    )

    output_pdf = "carta_la_cholita.pdf"
    
    print(f"Generando PDF ({output_pdf})...")
    with open(output_pdf, "w+b") as result_file:
        pisa_status = pisa.CreatePDF(
            html_renderizado,
            dest=result_file,
            encoding='utf-8'
        )
        
        if not pisa_status.err: # type: ignore
            print("¡PDF Generado con éxito! Revisa tu carpeta.")
        else:
            print("Hubo un error al generar el PDFs.")

if __name__ == "__main__":
    generar_carta()