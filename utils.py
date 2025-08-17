import re
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP

def limpar_cpf(cpf):
    """Remove caracteres não numéricos do CPF"""
    return re.sub(r'\D', '', cpf or '')

def validar_cpf(cpf):
    """Valida CPF brasileiro"""
    cpf = limpar_cpf(cpf)
    
    if len(cpf) != 11:
        return False
    
    # Verifica se todos os dígitos são iguais
    if cpf == cpf[0] * 11:
        return False
    
    # Calcula o primeiro dígito verificador
    soma = 0
    for i in range(9):
        soma += int(cpf[i]) * (10 - i)
    
    resto = soma % 11
    if resto < 2:
        digito1 = 0
    else:
        digito1 = 11 - resto
    
    if int(cpf[9]) != digito1:
        return False
    
    # Calcula o segundo dígito verificador
    soma = 0
    for i in range(10):
        soma += int(cpf[i]) * (11 - i)
    
    resto = soma % 11
    if resto < 2:
        digito2 = 0
    else:
        digito2 = 11 - resto
    
    return int(cpf[10]) == digito2

def formatar_cpf(cpf):
    """Formata CPF com pontos e hífen"""
    cpf = limpar_cpf(cpf)
    if len(cpf) == 11:
        return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:11]}"
    return cpf

def valor_para_numero(valor_str):
    """Converte string de valor para número"""
    if not valor_str:
        return 0
    
    # Remove pontos e converte vírgula para ponto
    valor_limpo = str(valor_str).replace('.', '').replace(',', '.')
    
    try:
        return float(valor_limpo)
    except ValueError:
        return 0

def formatar_valor_reais(valor):
    """Formata valor em reais brasileiros"""
    return f"R$ {valor:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')

def numero_para_extenso(valor):
    """Converte número para extenso em português brasileiro"""
    
    # Dicionários para conversão
    unidades = ['', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove']
    especiais = ['dez', 'onze', 'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove']
    dezenas = ['', '', 'vinte', 'trinta', 'quarenta', 'cinquenta', 'sessenta', 'setenta', 'oitenta', 'noventa']
    centenas = ['', 'cem', 'duzentos', 'trezentos', 'quatrocentos', 'quinhentos', 'seiscentos', 'setecentos', 'oitocentos', 'novecentos']
    
    def converter_grupo(numero):
        """Converte um grupo de até 3 dígitos"""
        if numero == 0:
            return ''
        
        resultado = []
        
        # Centenas
        centena = numero // 100
        if centena > 0:
            if numero == 100:
                resultado.append('cem')
            else:
                resultado.append(centenas[centena])
        
        resto = numero % 100
        
        # Dezenas e unidades
        if resto >= 10 and resto <= 19:
            resultado.append(especiais[resto - 10])
        else:
            dezena = resto // 10
            unidade = resto % 10
            
            if dezena > 0:
                resultado.append(dezenas[dezena])
            
            if unidade > 0:
                resultado.append(unidades[unidade])
        
        return ' e '.join(resultado)
    
    if valor == 0:
        return 'zero reais'
    
    # Separar reais e centavos
    valor_decimal = Decimal(str(valor)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    reais = int(valor_decimal)
    centavos = int((valor_decimal % 1) * 100)
    
    resultado = []
    
    # Converter reais
    if reais > 0:
        grupos = []
        nomes_grupos = ['', 'mil', 'milhões', 'bilhões']
        
        grupo_index = 0
        temp_reais = reais
        
        while temp_reais > 0:
            grupo = temp_reais % 1000
            if grupo > 0:
                grupo_texto = converter_grupo(grupo)
                
                if grupo_index == 1:  # Milhares
                    if grupo == 1:
                        grupos.insert(0, f"{grupo_texto} mil")
                    else:
                        grupos.insert(0, f"{grupo_texto} mil")
                elif grupo_index == 2:  # Milhões
                    if grupo == 1:
                        grupos.insert(0, f"{grupo_texto} milhão")
                    else:
                        grupos.insert(0, f"{grupo_texto} milhões")
                elif grupo_index == 3:  # Bilhões
                    if grupo == 1:
                        grupos.insert(0, f"{grupo_texto} bilhão")
                    else:
                        grupos.insert(0, f"{grupo_texto} bilhões")
                else:
                    grupos.insert(0, grupo_texto)
            
            temp_reais //= 1000
            grupo_index += 1
        
        reais_texto = ' e '.join(grupos)
        
        if reais == 1:
            resultado.append(f"{reais_texto} real")
        else:
            resultado.append(f"{reais_texto} reais")
    
    # Converter centavos
    if centavos > 0:
        centavos_texto = converter_grupo(centavos)
        
        if centavos == 1:
            resultado.append(f"{centavos_texto} centavo")
        else:
            resultado.append(f"{centavos_texto} centavos")
    
    return ' e '.join(resultado)

def formatar_data_brasileira(data_str):
    """Formata data no padrão brasileiro"""
    try:
        data = datetime.strptime(data_str, '%Y-%m-%d')
        return data.strftime('%d/%m/%Y')
    except ValueError:
        return data_str

def data_para_extenso(data_str):
    """Converte data para formato extenso brasileiro"""
    meses = [
        '', 'janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho',
        'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'
    ]
    
    try:
        data = datetime.strptime(data_str, '%Y-%m-%d')
        dia = data.day
        mes = meses[data.month]
        ano = data.year
        
        return f"{dia} de {mes} de {ano}"
    except ValueError:
        return data_str

def gerar_recibo_template(nome, cpf, valor_numerico, valor_extenso, data, data_extenso, assinante, descricao=""):
    """Gera template do recibo"""
    
    # Incluir descrição apenas se preenchida
    descricao_texto = f"\nReferente a: {descricao}" if descricao else ""
    
    template = f"""RECIBO

Remetente:
Escritório Sousa Borges Advocacia
CNPJ: 47.818.773/0001-10
Endereço: Rua Eng. Antônio José Ribeiro – Ernesto Geisel

Recebido de:
{nome} – CPF: {cpf}

A importância de:
{valor_numerico} ({valor_extenso}){descricao_texto}

Data de emissão: {data}

Por ser verdade, firmo o presente.

João Pessoa, {data_extenso}

__________________________________
{assinante}"""
    
    return template

def gerar_contrato_template(dados):
    """Gera template do contrato de honorários"""
    
    advogado = dados['advogado']
    cliente = dados['cliente']
    contrato = dados.get('contrato', {})
    
    # Formatar CPF
    cpf_formatado = formatar_cpf(limpar_cpf(cliente['cpf']))
    
    # Converter valores
    valor_honorarios = valor_para_numero(contrato.get('valorHonorarios', '0'))
    valor_entrada = valor_para_numero(contrato.get('valorEntrada', '0'))
    valor_restante = valor_honorarios - valor_entrada
    
    valor_honorarios_texto = numero_para_extenso(valor_honorarios)
    
    template = f"""CONTRATO DE HONORÁRIOS ADVOCATÍCIOS

CONTRATANTE

Nome: {cliente['nome']}
CPF: {cpf_formatado}
Endereço: {cliente['endereco']}
E-mail: {cliente.get('email', '')}

CONTRATADO

Nome: {advogado['nome']}
OAB/PB: {advogado['oab']}
Endereço: {advogado['endereco']}
E-mail: {advogado['email']}

Pelo presente instrumento particular de honorários advocatícios, convencionam o quanto segue:

Cláusula Primeira: O advogado Contratado se obriga, face ao mandato judicial que lhe fora outorgado, a prestar seus serviços profissionais representando a Contratante na propositura de {contrato.get('objetoAcao', 'AÇÃO JUDICIAL')} com o objetivo de pleitear os direitos da Contratante.

Parágrafo primeiro - Compromete-se o(a) CONTRATADO(A) a prestar serviços advocatícios, inerentes as atividades profissionais, na defesa dos interesses da CONTRATANTE, todavia sem o compromisso de resultado, mas sim, com todo afinco, dedicação, técnica, conhecimento e ética profissional possíveis.

Parágrafo segundo - Estão inclusos no escopo dos serviços contratados, caso necessário seja, manejos e/ou defesas apenas em primeiro grau, sendo que, para recursos em instancias superiores, deverá ser firmado aditivo a este instrumento de contrato estipulando os honorários adicionais.

Parágrafo terceiro - Para efeito do objeto deste ajuste de prestação de serviços e honorários a CONTRATANTE se compromete a fornecer todas as informações necessárias, assim como as pertinentes procurações sob pena de rescisão e sujeição as respectivas penalidades.

Cláusula Segunda: Em remuneração pelos serviços, o advogado Contratado receberá da parte Contratante os honorários no valor total de {formatar_valor_reais(valor_honorarios)} ({valor_honorarios_texto})"""
    
    if valor_entrada > 0:
        valor_entrada_texto = numero_para_extenso(valor_entrada)
        valor_restante_texto = numero_para_extenso(valor_restante)
        template += f", sendo {formatar_valor_reais(valor_entrada)} ({valor_entrada_texto}) no momento da assinatura deste contrato, mediante PIX ou link de pagamento, e {formatar_valor_reais(valor_restante)} ({valor_restante_texto}) ao final do processo, no ato da prolatação da sentença."
    else:
        template += " a serem pagos conforme acordo entre as partes."
    
    template += f"""

Parágrafo Primeiro: Nos honorários avençados não estão incluídas as despesas processuais de viagens, fotocópias, despesas para elaboração de conta de liquidação e outras, que deverão ser pagas à parte pelo Contratante, caso necessárias ao bom andamento do processo, das quais, todavia, serão prestadas contas pelo Contratado ao Contratante sempre que esse desejar.

Cláusula terceira: A Contratante se obriga a fornecer a documentação necessária à propositura e andamento da ação; pagar todas as despesas derivadas da causa, tais como custas processuais judiciais, periciais e honorários advocatícios da parte contrária, em caso de eventual sucumbência; despesas com viagens, xerox, certidões, averbações e outras, como honorários advocatícios contratuais.

Cláusula quarta: O Contratado se obriga a promover a defesa dos interesses da Contratante na ação já mencionada, até última instância, com diligência e dedicação.

Cláusula quinta: Pelo pactuado neste contrato, obrigam-se os Contratantes e seus sucessores.

Cláusula sexta: O Contratante fica obrigado a, sempre que houver mudança de endereço, telefone ou e-mail, comunicar imediatamente o Contratado.

Cláusula sétima: A inobservância por parte da Contratante, de qualquer cláusula deste instrumento acarretará a rescisão deste contrato, independente de notificações e avisos, ficando sujeito aos honorários previstos na Cláusula Segunda, bem como multa contratual de 20% sobre os mesmos, mais juros de 1% ao mês e correção monetária pelo índice INPC.

Cláusula oitava: Fica eleito o Foro da Comarca de JOÃO PESSOA - PB para dirimir quaisquer dúvidas oriundas deste contrato, bem como para execução do preço ajustado. Não reconhecendo outro por mais privilegiado que seja.

Estando em pleno acordo, assinam o presente em 02 (duas) vias de igual teor e forma.

João Pessoa, data da assinatura eletrônica.

CONTRATADO                          CONTRATANTE

OAB/PB {advogado['oab']}

{advogado['nome']}                  {cliente['nome']}"""
    
    return template

def gerar_procuracao_template(dados):
    """Gera template da procuração"""
    
    advogado = dados['advogado']
    cliente = dados['cliente']
    
    # Formatar CPF
    cpf_formatado = formatar_cpf(limpar_cpf(cliente['cpf']))
    
    # Data atual por extenso
    hoje = datetime.now()
    data_extenso = data_para_extenso(hoje.strftime('%Y-%m-%d'))
    
    template = f"""P R O C U R A Ç Ã O

Outorgante: {cliente['nome'].upper()}, brasileiro, inscrito no CPF sob o nº {cpf_formatado}, residente e domiciliado em {cliente['endereco']}.

OUTORGADO: Dr. {advogado['nome']}, brasileiro, advogado, inscrito na Ordem dos Advogados do Brasil – Seccional Paraíba sob o nº {advogado['oab']}, com endereço profissional em {advogado['endereco']}, endereço eletrônico: {advogado['email']}, onde recebe as devidas notificações.

PODERES: Vem através do presente instrumento particular de mandato, o OUTORGANTE nomeia e constitui como seu procurador o OUTORGADO, concedendo-lhe amplos poderes, inerentes ao bom e fiel cumprimento deste mandato, podendo, portanto, promover quaisquer medidas judiciais ou administrativas, assinar termo, oferecer defesa, direta ou indireta, interpor recursos, ajuizar ações e conduzir os respectivos processos, solicitar, providenciar e ter acesso a documentos de qualquer natureza, junto a repartições públicas e privadas, fazer requerimentos, dar andamento aos processos, firmar termo, assinar petições, recursos, contestações, tréplicas, memoriais, razões, representações, reclamações, além de interpor embargos, medidas cautelares, sustentação oral, bem como acompanhar os feitos em todas as suas fases e instâncias.

PODERES ESPECÍFICOS: A presente procuração outorga ao Advogado acima descrito, os poderes especiais para confessar, reconhecer a procedência do pedido, transigir, desistir, renunciar ao direito sobre que se funda a ação, firmar compromissos ou acordos, receber valores, dar e receber quitação, receber e dar quitação, levantar ou receber RPV e ALVARÁS, pedir a justiça gratuita e assinar declaração de hipossuficiência econômica, em conformidade com a norma do art. 105 do Código de Processo Civil.

João Pessoa - PB, {data_extenso}

________________________________________________________________
{cliente['nome'].upper()}"""
    
    return template
