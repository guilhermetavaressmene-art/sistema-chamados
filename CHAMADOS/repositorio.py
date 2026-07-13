import database

def executar(codigo, parametro):
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute(codigo, parametro)

    conexao.commit()
    conexao.close()

#USUARIOS
    
def cadastrar_usuario(nome, email, senha):
    executar("""
             INSERT INTO usuarios
             (nome,
             email,
             senha)
             
             VALUES (?, ?, ?)
             """,
             (nome, email, senha))
    
def listar_usuarios():
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute("""
                   SELECT id, nome, email
                   FROM usuarios
                   """)
    
    usuarios = cursor.fetchall()

    conexao.close()
    return usuarios

def buscar_usuario(id_usuario):
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute("""
                   SELECT id, nome, email
                   FROM usuarios
                   WHERE id = ?
                   """,
                   (id_usuario,))
    
    usuario = cursor.fetchone()

    conexao.close()
    return usuario
    
def desativar_usuario(id_usuario):
    executar("""
             UPDATE usuarios
             SET atividade = 'inativo'
             WHERE id = ?
             """,
             (id_usuario,))
    
def atividade_usuario(id_usuario):
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute("""
             SELECT atividade
             FROM usuarios
             WHERE id = ?
             """,
             (id_usuario,))
    
    atividade = cursor.fetchone()
    
    conexao.close()
    return atividade[0]

def atualizar_usuario(nome, email, senha, id_usuario):
    executar("""
             UPDATE usuarios
             SET nome = ?, email = ?, senha = ?
             WHERE id = ?
             """,
             (nome, email, senha, id_usuario))

def qtdChamados_usuario(id_usuario):
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute("""
                   SELECT COUNT(*)
                   FROM chamados
                   WHERE id_usuario = ?
                   """,
                   (id_usuario,))
    
    quantidade_chamados = cursor.fetchone()
    
    conexao.close()
    return quantidade_chamados[0][0]

#TECNICOS
def cadastrar_tecnico(nome, email, senha, salario, cargo):
    executar("""
             INSERT INTO tecnicos
             (nome,
             email,
             senha,
             salario,
             cargo)

             VALUES (?, ?, ?, ?, ?)
             """,
             (nome, email, senha, salario, cargo))
    
def listar_tecnicos():
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute("""
             SELECT id, nome, email
             FROM tecnicos
             WHERE atividade = 'ativo'
             """)
    
    tecnicos = cursor.fetchall()

    conexao.close()
    return tecnicos
    
def buscar_tecnico(id_tecnico):
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute("""
                   SELECT *
                   FROM tecnicos
                   WHERE id = ?
                   """,
                   (id_tecnico,))
    
    tecnico_buscado = cursor.fetchone()

    conexao.close()
    return tecnico_buscado
    
def desativar_tecnico(id_tecnico):
    executar("""
             UPDATE tecnicos
             SET atividade = 'inativo'
             WHERE id = ?
             """,
             (id_tecnico,))
    
def atividade_tecnico(id_tecnico):
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute("""
             SELECT atividade
             FROM tecnicos
             WHERE id = ?
             """,
             (id_tecnico,))
    
    atividade = cursor.fetchone()

    conexao.close()
    return atividade[0]

def atualizar_tecnico(nome, email, senha, id_tecnico):
    executar("""
             UPDATE tecnicos
             SET nome = ?, email = ?, senha = ?
             WHERE id = ?
             """,
             (nome, email, senha, id_tecnico))

def atualizar_tecnico_adm(salario, cargo, id_tecnico):
    executar("""
             UPDATE tecnicos
             SET salario = ?, cargo = ?
             WHERE id = ?
             """,
             (salario, cargo, id_tecnico))
    
def qtdChamados_tecnico(id_tecnico):
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute("""
                   SELECT id
                   FROM chamados
                   WHERE id_tecnico = ?
                   """,
                   (id_tecnico,))
    
    chamados = cursor.fetchall()

    conexao.close()
    return chamados

#CHAMADOS

def abrir_chamado(titulo, descricao, prioridade, id_usuario):
    executar("""
             INSERT INTO chamados
             (titulo,
             descricao,
             prioridade,
             id_usuario)

             VALUES (?, ?, ?, ?)
             """,
             (titulo,
              descricao,
              prioridade,
              id_usuario))
    
def listar_chamados():
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute("""
                   SELECT titulo, status, id_usuario
                   FROM chamados
                   """)
    
    chamados = cursor.fetchall()

    conexao.close()
    return chamados

def buscar_chamado(id_chamado):
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute("""
                   SELECT titulo, status, id_usuario, id_tecnico
                   FROM chamados
                   WHERE id = ?
                   """,
                   (id_chamado,))
    
    chamado = cursor.fetchone()

    conexao.close()
    return chamado

def assumir_chamado(id_chamado, id_tecnico):
    executar("""
             UPDATE chamados
             SET id_tecnico = ?, status = 'em andamento'
             WHERE id = ?
             """, 
             (id_tecnico, id_chamado))
    
def verificar_status_chamado(id_chamado):
    conexao = database.conexao()
    cursor = conexao.cursor()

    cursor.execute("""
                   SELECT status
                   FROM chamados
                   WHERE id = ?
                   """,
                   (id_chamado,))
    
    status = cursor.fetchone()
    conexao.close()

    if status is None:
        return None
    
    return status[0]

def concluir_chamado(id_chamado):
    executar("""
             UPDATE chamados
             SET status = 'concluido'
             WHERE id = ?
             """,
             (id_chamado,))
    
def cancelar_chamado(id_chamado):
    executar("""
             UPDATE chamados
             SET status = 'cancelado'
             WHERE id = ?
             """,
             (id_chamado,))
    
def atualizar_tecnico_chamado(id_tecnico, id_chamado):
    executar("""
             UPDATE chamados
             SET id_tecnico = ?
             WHERE id = ?
             """,
             (id_tecnico, id_chamado))

def atualizar_chamados_tecnico_inativo(id_tecnico):
    executar("""
             UPDATE chamados
             SET status = 'aberto', id_tecnico = NULL
             WHERE id_tecnico = ? AND status = 'em andamento'
             """,
             (id_tecnico,))