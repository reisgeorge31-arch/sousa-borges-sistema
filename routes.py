from flask import render_template, request, jsonify, session
from app import app
import utils
import logging

@app.route('/')
def index():
    """Página inicial do sistema"""
    return render_template('index.html')

@app.route('/recibos')
def recibos():
    """Módulo de geração de recibos"""
    return render_template('recibos.html')

@app.route('/contratos')
def contratos():
    """Módulo de contratos e procurações"""
    return render_template('contratos.html')

@app.route('/conversor')
def conversor():
    """Módulo de conversão de documentos"""
    return render_template('conversor.html')

@app.route('/gerar-recibo', methods=['POST'])
def gerar_recibo():
    """Gerar recibo com validação e formatação"""
    try:
        dados = request.get_json()
        
        # Validar dados obrigatórios
        campos_obrigatorios = ['nome', 'cpf', 'valor', 'data', 'assinante']
        for campo in campos_obrigatorios:
            if not dados.get(campo, '').strip():
                return jsonify({
                    'sucesso': False,
                    'erro': f'Campo {campo} é obrigatório'
                }), 400
        
        # Validar CPF
        cpf_limpo = utils.limpar_cpf(dados['cpf'])
        if not utils.validar_cpf(cpf_limpo):
            return jsonify({
                'sucesso': False,
                'erro': 'CPF inválido'
            }), 400
        
        # Converter valor para número
        valor_numerico = utils.valor_para_numero(dados['valor'])
        if valor_numerico <= 0:
            return jsonify({
                'sucesso': False,
                'erro': 'Valor deve ser maior que zero'
            }), 400
        
        # Converter valor para extenso
        valor_extenso = utils.numero_para_extenso(valor_numerico)
        
        # Formatar data
        data_formatada = utils.formatar_data_brasileira(dados['data'])
        data_extenso = utils.data_para_extenso(dados['data'])
        
        # Gerar recibo
        recibo_texto = utils.gerar_recibo_template(
            nome=dados['nome'].strip(),
            cpf=utils.formatar_cpf(cpf_limpo),
            valor_numerico=utils.formatar_valor_reais(valor_numerico),
            valor_extenso=valor_extenso,
            data=data_formatada,
            data_extenso=data_extenso,
            assinante=dados['assinante'].strip(),
            descricao=dados.get('descricao', '').strip()
        )
        
        return jsonify({
            'sucesso': True,
            'recibo': recibo_texto
        })
        
    except Exception as e:
        logging.error(f"Erro ao gerar recibo: {str(e)}")
        return jsonify({
            'sucesso': False,
            'erro': 'Erro interno do servidor'
        }), 500

@app.route('/gerar-modelo-documento', methods=['POST'])
def gerar_modelo_documento():
    """Gerar contrato ou procuração"""
    try:
        dados = request.get_json()
        
        # Validar tipo de documento
        if dados.get('tipo') not in ['contrato', 'procuracao']:
            return jsonify({
                'sucesso': False,
                'erro': 'Tipo de documento inválido'
            }), 400
        
        # Validar dados obrigatórios
        if not dados.get('advogado', {}).get('nome'):
            return jsonify({
                'sucesso': False,
                'erro': 'Nome do advogado é obrigatório'
            }), 400
        
        if not dados.get('cliente', {}).get('nome'):
            return jsonify({
                'sucesso': False,
                'erro': 'Nome do cliente é obrigatório'
            }), 400
        
        # Validar CPF do cliente
        cpf_cliente = utils.limpar_cpf(dados.get('cliente', {}).get('cpf', ''))
        if not utils.validar_cpf(cpf_cliente):
            return jsonify({
                'sucesso': False,
                'erro': 'CPF do cliente inválido'
            }), 400
        
        # Gerar documento baseado no tipo
        if dados['tipo'] == 'contrato':
            documento = utils.gerar_contrato_template(dados)
        else:
            documento = utils.gerar_procuracao_template(dados)
        
        return jsonify({
            'sucesso': True,
            'documento': documento
        })
        
    except Exception as e:
        logging.error(f"Erro ao gerar documento: {str(e)}")
        return jsonify({
            'sucesso': False,
            'erro': 'Erro interno do servidor'
        }), 500

@app.route('/validar-cpf', methods=['POST'])
def validar_cpf_route():
    """Endpoint para validação de CPF"""
    try:
        dados = request.get_json()
        cpf = dados.get('cpf', '')
        cpf_limpo = utils.limpar_cpf(cpf)
        
        return jsonify({
            'valido': utils.validar_cpf(cpf_limpo),
            'cpf_formatado': utils.formatar_cpf(cpf_limpo) if utils.validar_cpf(cpf_limpo) else ''
        })
        
    except Exception as e:
        logging.error(f"Erro ao validar CPF: {str(e)}")
        return jsonify({
            'valido': False,
            'erro': str(e)
        }), 500

@app.route('/converter-valor-extenso', methods=['POST'])
def converter_valor_extenso():
    """Converter valor numérico para extenso"""
    try:
        dados = request.get_json()
        valor = dados.get('valor', '')
        valor_numerico = utils.valor_para_numero(valor)
        
        if valor_numerico <= 0:
            return jsonify({
                'sucesso': False,
                'erro': 'Valor deve ser maior que zero'
            }), 400
        
        valor_extenso = utils.numero_para_extenso(valor_numerico)
        
        return jsonify({
            'sucesso': True,
            'valor_extenso': valor_extenso,
            'valor_formatado': utils.formatar_valor_reais(valor_numerico)
        })
        
    except Exception as e:
        logging.error(f"Erro ao converter valor: {str(e)}")
        return jsonify({
            'sucesso': False,
            'erro': 'Erro ao converter valor'
        }), 500

@app.errorhandler(404)
def page_not_found(e):
    """Página de erro 404"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    """Página de erro 500"""
    return render_template('500.html'), 500
