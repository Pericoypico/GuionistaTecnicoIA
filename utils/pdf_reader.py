import PyPDF2


def extraer_texto_pdf(archivo_pdf):

    lector = PyPDF2.PdfReader(archivo_pdf)

    texto = ""

    for pagina in lector.pages:
        contenido = pagina.extract_text()

        if contenido:
            texto += contenido + "\n"

    return texto
