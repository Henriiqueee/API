# pib install falsk
from flask import Flask, request, make_response, jsonify

# Importação da base de dados
from bd import Carros

# Esse módulo do Flask vai subir a nossa API localmente
# Vamos instanciar o modulo Flask na nossa variavel app
app = Flask("carros")

# METODO 1 - VISUALIZAÇÃO DE DADOS (GET)
# 1 - O que esse metodo vai fazer? 
# 2 - Onde ele vai fazer?
@app.route("/carrinho", methods=["GET"])
def get_carros(): #Metodo
    return Carros #Retorna a base de dados    

# METODO 1.1 - VISUALIZAÇÃO DE DADOS POR ID(GET)
@app.route("/carrinho/<int:id>", methods=["GET"])
def get_carros_id(id): #Metodo
    for carro in Carros: #Percorre a base de dados
        if carro.get("id") == id: #Verifica se o id da base de dados e igual ao id da url
            return jsonify(carro) #Retorna a base de dados



# METODO 2 - CRIAR NOVOS REGISTROS (POST)
# 1 - Verificar os dados que estao passando na requisicao e armazenr na base de dados
@app.route("/carrinho", methods=["POST"])
def criar_carro():
    carro = request.json
    Carros.append(carro)
    return make_response(
        jsonify(
            mensagem="Carro cadastrado com sucesso!!",
            carrinho=carro
        )
    )

# METODO 3 - DELETAR REGISTROS (DELETE)
@app.route("/carrinho/<int:id>",methods=["DELETE"])
def deletar_carro(id):
    for indice, carro in enumerate(Carros): #Percorre a base de dados
        if carro.get("id") == id:
            del Carros[indice]
            return jsonify(
                {'mensagem': "Carro deletado com sucesso!!"}
            )
        
        # METODO 4 - EDITAR OS REGISTROS (PUT)
@app.route("/carrinho/<int:id>",methods=["PUT"])
def editar_carro(id):
    carro_alterado = request.get_json()
    for indice, carro in enumerate(Carros): #Percorre a base de dados
        if carro.get("id") == id:
            Carros[indice].update(carro_alterado)
            return jsonify(Carros[indice],
                {'mensagem': "Carro editado com sucesso!!"}
            )

app.run(port=5000, host='localhost', debug=True)