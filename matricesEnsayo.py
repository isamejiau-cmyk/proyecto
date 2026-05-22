"""
PROYECTO:
ANALIZADOR ESTRUCTURAL MATRICIAL

AUTOR:
Laura Sofía Restrepo Ardila
Isabella Mejía Urueña

DESCRIPCIÓN:
Sistema visual de análisis estructural
mediante matrices y álgebra lineal.

REQUISITOS:
pip install numpy matplotlib
"""

import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# =====================================================
# FUNCIONES
# =====================================================

def convertir_matriz(texto):

    filas = texto.strip().split("\n")

    matriz = []

    for fila in filas:

        valores = [float(x) for x in fila.split()]

        matriz.append(valores)

    return np.array(matriz)


def interpretar_estructura(matriz, determinante):

    maximo = np.max(matriz)

    minimo = np.min(matriz)

    posicion_max = np.unravel_index(np.argmax(matriz), matriz.shape)

    interpretacion = ""

    # -------------------------------------------------

    if abs(determinante) < 0.001:

        interpretacion += (
            "• La estructura presenta una posible "
            "INESTABILIDAD estructural.\n\n"
        )

    else:

        interpretacion += (
            "• La estructura presenta estabilidad "
            "matricial.\n\n"
        )

    # -------------------------------------------------

    if maximo >= 8:

        interpretacion += (
            "• Existe una ALTA concentración de "
            "fuerzas en la zona inferior derecha.\n\n"
        )

    elif maximo >= 5:

        interpretacion += (
            "• La estructura presenta fuerzas "
            "moderadas.\n\n"
        )

    else:

        interpretacion += (
            "• Las fuerzas estructurales son bajas.\n\n"
        )

    # -------------------------------------------------

    interpretacion += (
        f"• Nodo crítico detectado: {posicion_max}\n\n"
    )

    # -------------------------------------------------

    rango = maximo - minimo

    if rango > 5:

        interpretacion += (
            "• Existe una variación progresiva "
            "de fuerzas.\n\n"
        )

    else:

        interpretacion += (
            "• La distribución de cargas es uniforme.\n\n"
        )

    # -------------------------------------------------

    interpretacion += (
        "• Se recomienda reforzar las zonas "
        "con mayor intensidad estructural."
    )

    return interpretacion


def crear_mapa_calor(matriz):

    for widget in frame_grafica.winfo_children():
        widget.destroy()

    figura = plt.Figure(figsize=(5, 4), dpi=100)

    ax = figura.add_subplot(111)

    mapa = ax.imshow(matriz, cmap="jet")

    figura.colorbar(mapa)

    ax.set_title(
        "Mapa de Calor Estructural",
        color="white"
    )

    ax.set_xlabel("Columnas", color="white")
    ax.set_ylabel("Filas", color="white")

    ax.set_facecolor("#1a1a1a")

    figura.patch.set_facecolor("#1a1a1a")

    ax.tick_params(colors="white")

    canvas = FigureCanvasTkAgg(
        figura,
        master=frame_grafica
    )

    canvas.draw()

    canvas.get_tk_widget().pack(fill="both", expand=True)


def analizar():

    try:

        texto = entrada_matriz.get(
            "1.0",
            tk.END
        )

        matriz = convertir_matriz(texto)

        determinante = np.linalg.det(matriz)

        maximo = np.max(matriz)

        minimo = np.min(matriz)

        eigenvalores, _ = np.linalg.eig(matriz)

        gradiente = np.gradient(matriz)

        interpretacion = interpretar_estructura(
            matriz,
            determinante
        )

        # =====================================================
        # RESULTADOS
        # =====================================================

        label_det.config(
            text=f"{determinante:.4f}"
        )

        label_max.config(
            text=f"{maximo}"
        )

        label_min.config(
            text=f"{minimo}"
        )

        label_estado.config(
            text=(
                "INESTABLE"
                if abs(determinante) < 0.001
                else "ESTABLE"
            )
        )

        texto_interpretacion.config(
            state="normal"
        )

        texto_interpretacion.delete(
            "1.0",
            tk.END
        )

        texto_interpretacion.insert(
            tk.END,
            interpretacion
        )

        texto_interpretacion.config(
            state="disabled"
        )

        texto_resumen.config(
            state="normal"
        )

        texto_resumen.delete(
            "1.0",
            tk.END
        )

        texto_resumen.insert(
            tk.END,
            f"""
EIGENVALORES:
{eigenvalores}

GRADIENTE:
{gradiente}

MÁXIMO:
{maximo}

MÍNIMO:
{minimo}
"""
        )

        texto_resumen.config(
            state="disabled"
        )

        crear_mapa_calor(matriz)

    except Exception as e:

        messagebox.showerror(
            "ERROR",
            str(e)
        )


# =====================================================
# VENTANA PRINCIPAL
# =====================================================

ventana = tk.Tk()

ventana.title(
    "Analizador Estructural Matricial"
)

ventana.geometry("1600x900")

ventana.configure(bg="#0f0f0f")


# =====================================================
# TÍTULO
# =====================================================

titulo = tk.Label(
    ventana,
    text=(
        "ANÁLISIS ESTRUCTURAL "
        "MEDIANTE MATRICES"
    ),
    bg="#0f0f0f",
    fg="#53ff1a",
    font=("Arial", 28, "bold")
)

titulo.pack(pady=20)


subtitulo = tk.Label(
    ventana,
    text=(
        "Herramienta de análisis e "
        "interpretación estructural"
    ),
    bg="#0f0f0f",
    fg="white",
    font=("Arial", 12)
)

subtitulo.pack()


# =====================================================
# CONTENEDOR PRINCIPAL
# =====================================================

contenedor = tk.Frame(
    ventana,
    bg="#0f0f0f"
)

contenedor.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=15
)


# =====================================================
# PANEL IZQUIERDO
# =====================================================

panel_izquierdo = tk.Frame(
    contenedor,
    bg="#151515",
    width=300
)

panel_izquierdo.pack(
    side="left",
    fill="y",
    padx=10
)

# -----------------------------------------------------

titulo_entrada = tk.Label(
    panel_izquierdo,
    text="1. INGRESO DE MATRIZ",
    bg="#151515",
    fg="#3399ff",
    font=("Arial", 14, "bold")
)

titulo_entrada.pack(
    pady=10
)

# -----------------------------------------------------

entrada_matriz = tk.Text(
    panel_izquierdo,
    width=25,
    height=12,
    bg="black",
    fg="white",
    insertbackground="white",
    font=("Consolas", 15)
)

entrada_matriz.pack(
    padx=15,
    pady=10
)

entrada_matriz.insert(
    tk.END,
    "1 2 3\n4 5 6\n7 8 9"
)

# -----------------------------------------------------

boton_analizar = tk.Button(
    panel_izquierdo,
    text="▶ ANALIZAR",
    command=analizar,
    bg="#00aa00",
    fg="white",
    font=("Arial", 14, "bold"),
    relief="flat",
    padx=20,
    pady=10
)

boton_analizar.pack(
    pady=15
)

# -----------------------------------------------------

titulo_metodos = tk.Label(
    panel_izquierdo,
    text="2. MÉTODOS DE ANÁLISIS",
    bg="#151515",
    fg="#3399ff",
    font=("Arial", 14, "bold")
)

titulo_metodos.pack(
    pady=10
)

metodos = [
    "Determinante",
    "Matriz inversa",
    "Eigenvalores",
    "Máximos y mínimos",
    "Gradiente",
    "Interpretación estructural"
]

for metodo in metodos:

    tk.Label(
        panel_izquierdo,
        text=f"✔ {metodo}",
        bg="#151515",
        fg="white",
        anchor="w",
        font=("Arial", 12)
    ).pack(
        fill="x",
        padx=20,
        pady=5
    )


# =====================================================
# PANEL CENTRAL
# =====================================================

panel_central = tk.Frame(
    contenedor,
    bg="#0f0f0f"
)

panel_central.pack(
    side="left",
    fill="both",
    expand=True
)

# -----------------------------------------------------
# GRAFICA
# -----------------------------------------------------

frame_grafica = tk.Frame(
    panel_central,
    bg="#151515",
    height=400
)

frame_grafica.pack(
    fill="both",
    padx=10,
    pady=10
)

# -----------------------------------------------------
# RESULTADOS
# -----------------------------------------------------

frame_resultados = tk.Frame(
    panel_central,
    bg="#151515"
)

frame_resultados.pack(
    fill="x",
    padx=10,
    pady=10
)

# -----------------------------------------------------

tk.Label(
    frame_resultados,
    text="DETERMINANTE",
    bg="#151515",
    fg="white",
    font=("Arial", 12, "bold")
).grid(
    row=0,
    column=0,
    padx=20,
    pady=10
)

label_det = tk.Label(
    frame_resultados,
    text="0.000",
    bg="#151515",
    fg="#ffd700",
    font=("Arial", 18, "bold")
)

label_det.grid(
    row=1,
    column=0
)

# -----------------------------------------------------

tk.Label(
    frame_resultados,
    text="FUERZA MÁXIMA",
    bg="#151515",
    fg="white",
    font=("Arial", 12, "bold")
).grid(
    row=0,
    column=1,
    padx=20
)

label_max = tk.Label(
    frame_resultados,
    text="0",
    bg="#151515",
    fg="red",
    font=("Arial", 18, "bold")
)

label_max.grid(
    row=1,
    column=1
)

# -----------------------------------------------------

tk.Label(
    frame_resultados,
    text="FUERZA MÍNIMA",
    bg="#151515",
    fg="white",
    font=("Arial", 12, "bold")
).grid(
    row=0,
    column=2,
    padx=20
)

label_min = tk.Label(
    frame_resultados,
    text="0",
    bg="#151515",
    fg="#3399ff",
    font=("Arial", 18, "bold")
)

label_min.grid(
    row=1,
    column=2
)

# -----------------------------------------------------

tk.Label(
    frame_resultados,
    text="ESTABILIDAD",
    bg="#151515",
    fg="white",
    font=("Arial", 12, "bold")
).grid(
    row=0,
    column=3,
    padx=20
)

label_estado = tk.Label(
    frame_resultados,
    text="ESTABLE",
    bg="#151515",
    fg="#00ff00",
    font=("Arial", 18, "bold")
)

label_estado.grid(
    row=1,
    column=3
)

# -----------------------------------------------------
# RESUMEN
# -----------------------------------------------------

texto_resumen = tk.Text(
    panel_central,
    height=10,
    bg="#151515",
    fg="white",
    font=("Consolas", 11)
)

texto_resumen.pack(
    fill="both",
    padx=10,
    pady=10
)


# =====================================================
# PANEL DERECHO
# =====================================================

panel_derecho = tk.Frame(
    contenedor,
    bg="#151515",
    width=350
)

panel_derecho.pack(
    side="right",
    fill="y",
    padx=10
)

# -----------------------------------------------------

titulo_interpretacion = tk.Label(
    panel_derecho,
    text="INTERPRETACIÓN ESTRUCTURAL",
    bg="#151515",
    fg="#3399ff",
    font=("Arial", 14, "bold")
)

titulo_interpretacion.pack(
    pady=10
)

# -----------------------------------------------------

texto_interpretacion = tk.Text(
    panel_derecho,
    width=40,
    height=22,
    bg="black",
    fg="#66ff66",
    font=("Arial", 12),
    wrap="word"
)

texto_interpretacion.pack(
    padx=10,
    pady=10
)

texto_interpretacion.config(
    state="disabled"
)

# =====================================================

ventana.mainloop()