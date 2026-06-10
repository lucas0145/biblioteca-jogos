from flask import Flask, request, render_template, jsonify
import dados


app = Flask(__name__)
jogos = dados.carregar_do_arquivo()

@app.route('/')
def hello():
    return "Hello World!"

@app.route('/visualizador')
def visualizar():
    return render_template('visualizador.html', biblioteca=jogos)


@app.route("/visualizador/criar", methods=['POST', 'GET'])
def criar_jogo():

    if request.method == 'POST':

        try:

            novo_jogo = {
                "id": len(jogos) + 1,
                "titulo": request.form.get("titulo"),
                "desenvolvedor": request.form.get("desenvolvedor"),
                "genero": request.form.get("genero"),
                "data_lancamento": int(request.form.get("anoL")),
                "distribuidora": request.form.get("distribuidora"),
                "tempo_jogo": request.form.get("tempoJ")
            }

            jogos.append(novo_jogo)
            dados.salvar_no_arquivo(jogos)

            return render_template('visualizador.html', biblioteca=jogos)

        except ValueError:

            return("\n❌ ERRO: Valor de cadastro invalido")
    
    elif request.method == 'GET':

        return render_template('criar_jogo.html', biblioteca=jogos)



if (__name__ == '__main__'):
    app.run(debug=True)