from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Mensaje Especial</title>
    <style>
        body {
            font-family: Arial;
            text-align: center;
            margin-top: 100px;
        }
        button {
            font-size: 20px;
            padding: 15px 30px;
            cursor: pointer;
        }
        #mensaje {
            margin-top: 30px;
            font-size: 28px;
            color: red;
        }
    </style>
</head>
<body>

    <h1> Apretá el botón perri</h1>

    <button onclick="mostrar()"> -> Click acá <- </button>

    <div id="mensaje"></div>

    <script>
        function mostrar() {
            document.getElementById("mensaje").innerHTML = "🎄 ¡Feliz Navidad, soy tu mejor regalo este año! 🎄";
        }
    </script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run()
