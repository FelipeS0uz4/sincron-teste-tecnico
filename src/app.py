from flask import Flask, request, jsonify
from database import Base, engine, SessionLocal
from models import Paciente, Leito


app = Flask(__name__)
Base.metadata.create_all(bind=engine)

@app.route("/leito", methods=["POST"])
def criar_leito():
    session = SessionLocal()
    data = request.json
    novo = Leito(numero=data["numero"])
    session.add(novo)
    session.commit()
    session.refresh(novo)
    session.close()
    return jsonify({"mensagem": "Leito criado", 
                    "leito": {"id": novo.id, 
                              "numero": novo.numero, 
                              "status": novo.status}}), 201

@app.route("/paciente", methods=["POST"])
def cadastrar_paciente():
    session = SessionLocal()
    data = request.json
    novo = Paciente(
        nome=data["nome"],
        condicao=data.get("condicao", "Não informado"),
        prioridade=data.get("prioridade", "NORMAL")
    )
    session.add(novo)
    session.commit()
    session.refresh(novo)
    session.close()
    return jsonify({"mensagem": "Paciente cadastrado", 
                    "paciente": {"id": novo.id, 
                                 "nome": novo.nome}}), 201


@app.route("/atribuir/<int:paciente_id>/<int:leito_id>", methods=["PUT"])
def atribuir_leito(paciente_id, leito_id):
    session = SessionLocal()
    paciente = session.query(Paciente).get(paciente_id)
    leito = session.query(Leito).get(leito_id)
    
    ##Auxilio do ChatGPT para geração e correção dessas exceções
    if not paciente or not leito:
        session.close()
        return jsonify({"erro": "Paciente ou leito não encontrado"}), 404
    if leito.status != "LIVRE":
        session.close()
        return jsonify({"erro": "Leito em uso"}), 400
    if paciente.leito_id:
        leito_antigo = session.query(Leito).get(paciente.leito_id)
        if leito_antigo:
            leito_antigo.status = "LIVRE"
    ##Fim do auxilio
    
    leito.status = "OCUPADO"
    paciente.leito_id = leito.id
    paciente_nome = paciente.nome
    leito_numero = leito.numero
    session.commit()
    session.close()

    return jsonify({"mensagem": f"{paciente_nome} foi atribuído ao leito {leito_numero}"}), 200

@app.route("/liberar/<int:leito_id>", methods=["PUT"])
def liberar_leito(leito_id):
    session = SessionLocal()
    leito = session.query(Leito).get(leito_id)
    
    ##Auxilio do ChatGPT para geração e correção dessas exceções
    if not leito:
        session.close()
        return jsonify({"erro": "Leito não encontrado"}), 404
    if leito.status == "LIVRE":
        session.close()
        return jsonify({"mensagem": "Leito já está livre"}), 200
    paciente = session.query(Paciente).filter(Paciente.leito_id == leito.id).first()
    if paciente:
        paciente.leito_id = None
    ##Fim do auxilio
    
    leito.status = "LIVRE"
    leito_numero = leito.numero
    session.commit()
    session.close()
    return jsonify({"mensagem": f"Leito {leito_numero} liberado"}), 200

@app.route("/status/leito", methods=["GET"])
def status_leitos():
    session = SessionLocal()
    leitos = session.query(Leito).all()
    resultado = [
        {"numero": informacoes.numero, 
         "status": informacoes.status, 
         "paciente": informacoes.paciente[0].nome if informacoes.paciente else None}
        for informacoes in leitos
    ]
    session.close()
    return jsonify(resultado), 200

@app.route("/status/paciente", methods=["GET"])
def status_paciente():
    session = SessionLocal()
    pacientes = session.query(Paciente).all()
    resultado = [
        {"id": informacoes.id, 
         "nome": informacoes.nome, 
         "condicao": informacoes.condicao,
         "prioridade":informacoes.prioridade,
         "leito":informacoes.leito_id}
        for informacoes in pacientes
    ]
    session.close()
    return jsonify(resultado), 200

if __name__ == "__main__":
    app.run(debug=True)
