import services
import database

nome = 'aaaa'
email = 'bbbb'
senha = 'cccc'
salario = 3000
cargo = 'ddddd'
prioridade = 'C'

titulo = 'Oi'
descricao = 'aaaaaaaaaaaaa'

database.criar_tabelas()

services.assumir_chamado(3, 2)