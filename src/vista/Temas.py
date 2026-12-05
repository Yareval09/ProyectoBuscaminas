# Tema predeterminado
TEMA_PREDETERMINADO = "oscuro"

# Paletas de colores
TEMAS = {
    "oscuro": {
        "fondo_ventana": "#171B2B",
        "fondo_panel": "#242A40",
        "texto": "#F1F5FF",
        "texto_secundario": "#9DA9C7",
        "acento": "#A99AFF",
        "boton": "#3B4564",
        "boton_hover": "#4C587D",
        "casilla_cubierta": "#3B4564",
        "casilla_descubierta": "#20263A",
        "casilla_borde": "#323A53",
        "mina": "#F1F5FF",
        "fondo_mina": "#A94659",
        "bandera": "#F5B2BC",
        "victoria": "#83D6A4",
        "derrota": "#EF7777",
        "numeros": {
            1: "#86B8FF", 2: "#83D6A4", 3: "#FF919D", 4: "#C8A5FA",
            5: "#EFB77F", 6: "#68D8DF", 7: "#E1E1E1", 8: "#9DA9C7",
        },
    },
    "pastel": {
        "fondo_ventana": "#F8EDF5",
        "fondo_panel": "#FFF8FC",
        "texto": "#51425F",
        "texto_secundario": "#82708E",
        "acento": "#8557B0",
        "boton": "#DDC8ED",
        "boton_hover": "#CDB1E5",
        "casilla_cubierta": "#DDC8ED",
        "casilla_descubierta": "#F5E7E9",
        "casilla_borde": "#CAB2DD",
        "mina": "#FFFFFF",
        "fondo_mina": "#B84B68",
        "bandera": "#BE385B",
        "victoria": "#27823D",
        "derrota": "#BD394B",
        "numeros": {
            1: "#245ABB", 2: "#27823D", 3: "#BD394B", 4: "#7244A0",
            5: "#AF672C", 6: "#26868C", 7: "#333333", 8: "#665D70",
        },
    },
    "verde": {
        "fondo_ventana": "#244B35",
        "fondo_panel": "#326344",
        "texto": "#FFFFFF",
        "texto_secundario": "#C2D9B7",
        "acento": "#E4F5BA",
        "boton": "#477C55",
        "boton_hover": "#568E64",
        "casilla_cubierta": "#80AF55",
        "casilla_descubierta": "#E6CEAA",
        "casilla_borde": "#537E3F",
        "mina": "#FFFFFF",
        "fondo_mina": "#A94659",
        "bandera": "#8B183D",
        "victoria": "#E4F5BA",
        "derrota": "#FFB0AA",
        "numeros": {
            1: "#245ABB", 2: "#216B32", 3: "#A82D40", 4: "#7244A0",
            5: "#94501F", 6: "#17676D", 7: "#333333", 8: "#665D70",
        },
    },
}


# Consulta de un tema
def obtener_tema(nombre: str = TEMA_PREDETERMINADO) -> dict:
    return TEMAS[nombre]


# Consulta de los temas disponibles
def listar_temas() -> list:
    return list(TEMAS)