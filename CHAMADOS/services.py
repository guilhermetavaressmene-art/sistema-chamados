import repositorio

#VERIFICAÇÕES GLOBAIS   
def validar_nome_titulo(nomenclatura):
    nome_ou_titulo_normalizado = nomenclatura.strip().upper()

    if not nome_ou_titulo_normalizado:
        raise ValueError("Error: Caracteres Inválidos")
    
def validar_email(email):
    email_normalizado = email.strip()

    if not email_normalizado:
        raise ValueError("Error: Caracteres inválidos.")
    
def validar_senha(senha):
    senha_normalizada = senha.strip()

    if not senha_normalizada:
        raise ValueError("Error: Caracteres inválidos.")

#VERICAÇÕES P/ CHAMADOS
def verificar_chamados(itemChamado):
    if repositorio.buscar_chamado(itemChamado) is None:
        raise ValueError(f"Chamado não encontrado.")
    
    return
    
def validar_desc_chamado(descricao):
    descricao_normalizada = descricao.strip().upper()

    if not descricao_normalizada:
        raise ValueError("Descrição inválida.")
    
def validar_priori_chamado(prioridade):
    ranking_prioridade = ['A', 'B', 'C', 'D']

    prioridade_normalizada = prioridade.strip().upper()

    if prioridade_normalizada not in ranking_prioridade:
        raise ValueError("Prioridade inválida.")
    
    return prioridade_normalizada


#VERIFICAÇÕES P/ TECNICOS
def verificar_tecnicos(itemTecnico):
    if repositorio.buscar_tecnico(itemTecnico) is None:
        raise ValueError(f"Tecníco não encontrado.")
    
    if repositorio.atividade_tecnico(itemTecnico) == 'inativo':
        raise ValueError(f"Erro. Tecnico inativo.")
    
    return

def validar_cargo(cargo):
    cargo_normalizado = cargo.strip().upper()

    if not cargo_normalizado:
        raise ValueError("Tente novamente: Caracteres Inválidos")
    
def validar_salario(salario):
    if not isinstance(salario, (int, float)):
        raise ValueError("Erro. Apenas números.")

#VERIFICAÇÕES P/ USUARIOS
def verificar_usuario(itemUsuario):
    if repositorio.buscar_usuario(itemUsuario) is None:
        raise ValueError(f"Usuário não encontrado.")
    
    if repositorio.atividade_usuario(itemUsuario) == 'inativo':
        raise ValueError(f"Usuário inativo.")

    return

# CHAMADO
def abrir_chamado(titulo, descricao, prioridade, id_usuario):
    validar_nome_titulo(titulo)

    validar_desc_chamado(descricao)

    verificar_usuario(id_usuario)

    prioridade_normalizada = validar_priori_chamado(prioridade)
    
    repositorio.abrir_chamado(titulo, descricao, prioridade_normalizada, id_usuario)

def assumir_chamado(id_chamado, id_tecnico):
    verificar_chamados(id_chamado)

    verificar_tecnicos(id_tecnico)

    if repositorio.verificar_status_chamado(id_chamado) == 'aberto':
        repositorio.assumir_chamado(id_chamado, id_tecnico)
    else:
        raise ValueError("Este chamado não esta em aberto.")

def concluir_chamado(id_chamado, id_tecnico):
    verificar_chamados(id_chamado)

    verificar_tecnicos(id_tecnico)

    chamado = repositorio.buscar_chamado(id_chamado)

    status = repositorio.verificar_status_chamado(id_chamado)

    if status == 'em andamento':

        if chamado[3] == id_tecnico:
            repositorio.concluir_chamado(id_chamado)

        else:
            raise ValueError(
                "Apenas o Técnico responsável pode concluir o chamado."
                    )
            
    else:
        raise ValueError(
            "Este chamado não pode ser concluido."
                )

def cancelar_chamado(id_chamado):
    verificar_chamados(id_chamado)
    
    if repositorio.verificar_status_chamado(id_chamado) == 'concluido':
        raise ValueError("Chamado incancelavél.")
    
    if repositorio.verificar_status_chamado(id_chamado) == 'cancelado':
        raise ValueError("Este chamado ja está cancelado.")
    
    repositorio.cancelar_chamado(id_chamado)

def transferir_chamado(id_chamado, id_novo_tecnico):
    verificar_chamados(id_chamado)

    verificar_tecnicos(id_novo_tecnico)

    chamado = repositorio.buscar_chamado(id_chamado)

    if chamado[1] == 'em andamento':
        repositorio.atualizar_tecnico_chamado(id_novo_tecnico, 
                                              id_chamado)
        
    else:
        raise ValueError("Este chamado não pode ser concluído.")

# USUÁRIOS 
def cadastrar_usuario(nome, email, senha):
    validar_nome_titulo(nome)

    validar_email(email)

    validar_senha(senha)

    repositorio.cadastrar_usuario(nome, email, senha)

def buscar_usuario(id_usuario):
    verificar_usuario(id_usuario)

    usuario = repositorio.buscar_usuario(id_usuario)

    return usuario

def atualizar_usuario(nome, email, senha, id_usuario):
    verificar_usuario(id_usuario)

    validar_nome_titulo(nome)

    validar_email(email)

    validar_senha(senha)

    repositorio.atualizar_usuario(nome, email, senha, id_usuario)

def desativar_usuario(id_usuario):
    verificar_usuario(id_usuario)

    repositorio.desativar_usuario(id_usuario)

def usuario_chamados(id_usuario):
    verificar_usuario(id_usuario)

    quantidade_chamados = repositorio.qtdChamados_usuario(id_usuario)

    return quantidade_chamados

# TÉCNICOS
def cadastrar_tecnico(nome, email, senha, salario, cargo):
    validar_nome_titulo(nome)

    validar_email(email)

    validar_senha(senha)

    validar_salario(salario)

    validar_cargo(cargo)

    repositorio.cadastrar_tecnico(nome, email, senha, salario, cargo)

def buscar_tecnico(id_tecnico):
    verificar_tecnicos(id_tecnico)

    tecnico_encontrado = repositorio.buscar_tecnico(id_tecnico)

    return tecnico_encontrado

def atualizar_tecnico(nome, email, senha, id_tecnico):
    verificar_tecnicos(id_tecnico)

    validar_nome_titulo(nome)

    validar_email(email)

    validar_senha(senha)

    repositorio.atualizar_tecnico(nome, email, senha, id_tecnico)

def atualizar_tecnico_adm(salario, cargo, id_tecnico):
    verificar_tecnicos(id_tecnico)

    validar_salario(salario)

    validar_cargo(cargo)

    repositorio.atualizar_tecnico_adm(salario, cargo, id_tecnico)

def desativar_tecnico(id_tecnico):
    verificar_tecnicos(id_tecnico)

    repositorio.desativar_tecnico(id_tecnico)

    repositorio.atualizar_chamados_tecnico_inativo(id_tecnico)

def a():
    pass