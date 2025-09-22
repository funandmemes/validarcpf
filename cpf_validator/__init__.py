import azure.functions as func
import json
import re

def validar_cpf(cpf):
    cpf = re.sub(r'[^0-9]', '', cpf)
    if len(cpf) != 11:
        return False
    if cpf == cpf[0] * 11:
        return False
    def calc_digito(cpf, dig):
        soma = sum(int(cpf[i]) * (dig - i) for i in range(dig - 1))
        resto = (soma * 10) % 11
        return 0 if resto == 10 else resto
    return int(cpf[9]) == calc_digito(cpf, 10) and int(cpf[10]) == calc_digito(cpf, 11)

def main(req: func.HttpRequest) -> func.HttpResponse:
    cpf = req.params.get('cpf')
    if not cpf:
        try:
            req_body = req.get_json()
            cpf = req_body.get('cpf')
        except:
            pass
    if not cpf:
        return func.HttpResponse(
            json.dumps({"error": "CPF não fornecido"}),
            status_code=400,
            mimetype="application/json"
        )
    
    resultado = validar_cpf(cpf)
    return func.HttpResponse(
        json.dumps({"cpf": cpf, "valido": resultado}),
        status_code=200,
        mimetype="application/json"
    )

