import requests
from bs4 import BeautifulSoup
import json

BASE_URL = "https://www.aidedd.org/spell/es/"          # coloca aquí la URL base real
LIST_URL = BASE_URL          # o la ruta correcta de esa tabla

def scrape_descripcion(detalles_soup):
    description_div = detalles_soup.find("div", class_="description")
    if description_div:
        # Extraer texto limpio
        description = description_div.get_text(separator="\n").strip()
        return description
    
    return "Sin descripción"

def scrape_conjuros(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    conjuros = []

    # seleccionar todas las filas de la tabla
    rows = soup.select("table.liste tbody tr")

    for row in rows:
        cols = row.find_all("td")
        if not cols:
            continue
        # Nombre + enlace
        enlace_tag = row.select_one("td.item a")
        nombre = enlace_tag.text.strip()
        raw_link = enlace_tag["href"].strip().split("/")[-1]
        link = BASE_URL + raw_link

        # Otras columnas por índice
        nombre = cols[1].text.strip()
        nivel = cols[5].text.strip()
        escuela = cols[6].text.strip()
        lanzamiento = cols[7].text.strip()
        alcance = cols[8].text.strip()
        duracion = cols[8].text.strip()
        componentes = cols[10].text.strip()
        concentracion = cols[11].text.strip()
        concentracion = concentracion if concentracion else "No"
        ritual = cols[12].text.strip()
        ritual = ritual if ritual else "No"

        detalles = requests.get(link)
        detalles_soup = BeautifulSoup(detalles.text, "html.parser")
        descripcion = scrape_descripcion(detalles_soup)

        conjuros.append({
            "nombre": nombre,
            "link": link,
            "nivel": nivel,
            "escuela": escuela,
            "lanzamiento": lanzamiento,
            "alcance": alcance,
            "duración": duracion,
            "componentes": componentes,
            "concentración": concentracion,
            "ritual": ritual,
            "descripcion": descripcion
        })

    return conjuros


if __name__ == "__main__":
    datos = scrape_conjuros(LIST_URL)
    print(f"Total de conjuros scrapeados: {len(datos)}")

    # Guardar como JSON
    with open("conjuros.json", "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=4)

    print(f"Archivo JSON creado con {len(datos)} conjuros.")