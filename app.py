from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>TaskFlow</h1>
    <h2>Sistema de Gerenciamento de Tarefas</h2>
    <p>Projeto desenvolvido para a disciplina de Engenharia de Software.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)