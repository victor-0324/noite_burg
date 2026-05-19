
from flask import Blueprint, request, jsonify, session, redirect, url_for


delivery_app = Blueprint(
    "delivery_app",
    __name__,
    url_prefix="/delivery/",
    template_folder="templates",
    static_folder="static",
)

@delivery_app.route("cadastrar/lid", methods=["POST"])
def cadastrar_lid():
    """ Cadastra um novo lead para o processo de entrega.  """

    data = request.get_json()
    nome = data.get("nome")
    return jsonify({"message": f"Lead '{nome}' cadastrado com sucesso!"}), 201


