from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tarefas = []


@app.route("/")
def index():
    return render_template("index.html", tarefas=tarefas)


@app.route("/nova", methods=["GET", "POST"])
def nova():
    if request.method == "POST":
        titulo = request.form["titulo"]
        descricao = request.form["descricao"]
        prioridade = request.form["prioridade"]

        tarefas.append({
            "titulo": titulo,
            "descricao": descricao,
            "prioridade": prioridade
        })

        return redirect(url_for("index"))

    return render_template("form.html")

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):

    if id < 0 or id >= len(tarefas):
        return redirect(url_for("index"))

    if request.method == "POST":

        tarefas[id]["titulo"] = request.form["titulo"]
        tarefas[id]["descricao"] = request.form["descricao"]
        tarefas[id]["prioridade"] = request.form["prioridade"]

        return redirect(url_for("index"))

    return render_template(
        "form.html",
        tarefa=tarefas[id],
        editando=True
    )

@app.route("/excluir/<int:id>")
def excluir(id):
    if 0 <= id < len(tarefas):
        tarefas.pop(id)

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)