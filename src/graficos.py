"""Guardado de figuras de plotly express para el informe."""
import os

RUTA_FIG = '../informe/figuras'


def guardar(fig, nombre, alto=520):
    """Guarda la figura como PNG en informe/figuras (si kaleido no está disponible, solo avisa)."""
    os.makedirs(RUTA_FIG, exist_ok=True)
    try:
        fig.write_image(os.path.join(RUTA_FIG, f'{nombre}.png'), width=1000, height=alto, scale=2)
    except Exception as error:
        print(f'No se pudo guardar {nombre}.png ({type(error).__name__}); la figura se ve igual en el notebook.')
