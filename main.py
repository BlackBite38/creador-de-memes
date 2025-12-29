# Importar
from flask import Flask, render_template, request, send_from_directory
from typing import Optional

app = Flask(__name__)

# Resultados del formulario
@app.route("/", methods=["GET", "POST"])
def index():
        if request.method == "POST":
            selected_image: str = request.form.get("image-selector", "logo.svg")
            text_top: str = request.form.get("textTop", "")
            text_bottom: str = request.form.get("textBottom", "")
            selected_color_top: str = request.form.get("color-selector-top", "white")
            selected_color_bottom: str = request.form.get("color-selector-bottom", "white")
            text_top_y: Optional[str] = request.form.get("textTop_y", "0")
            text_top_x: Optional[str] = request.form.get("textTop_x", "0")
            text_bottom_y: Optional[str] = request.form.get("textBottom_y", "0")
            text_bottom_x: Optional[str] = request.form.get("textBottom_x", "0")
            return render_template(
                "index.html",
                selected_image=selected_image,
                text_top=text_top,
                text_bottom=text_bottom,
                selected_color_top=selected_color_top,
                selected_color_bottom=selected_color_bottom,
                text_top_y=text_top_y,
                text_top_x=text_top_x,
                text_bottom_y=text_bottom_y,
                text_bottom_x=text_bottom_x,
            )
        # Render por defecto (GET)
        return render_template("index.html", selected_image="logo.svg")


@app.route("/static/img/<path:filename>")
def serve_images(filename: str):
    """Sirve imágenes desde la carpeta static/img."""
    return send_from_directory("static/img", filename)

app.run(debug=True)
