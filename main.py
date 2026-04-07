# Relacionamento (1 para muitos)
# instalar o sqlalchemy (orm) - pip install sqlalchemy

from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

Base = declarative_base()

#  AULA 11 — Relacionamento Um para Muitos (1:N)
#  Exemplo: Um Departamento tem vários Funcionários.
#           Cada funcionário pertence a apenas UM departamento.

#Criar tabela eu crio uma classe
class Departamento(Base):
    __tablename__ = "departamentos"

    #Como criar colunas
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)

    funcionarios = relationship("Funcionario", back_populates="departamento")

    #Função de imprimir
    def __repr__(self):
        return f"Departamento: ID = {self.id} - NOME = {self.nome}"


#Criar a class Funcionario com as colunas: id, nome, cargo, salario
class Funcionario(Base):
    __tablename__ = "funcionarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    cargo = Column(String(100), nullable=False)
    salario = Column(Float, nullable=False)

    #ForeignKey é o que eu criar o vínuclo no banco
    departamento_id = Column(Integer, ForeignKey("departamentos.id"))

    #Relacionamento
    departamento = relationship("Departamento", back_populates="funcionarios")

    def __repr__(self):
        return f"Funcionario: ID = {self.id} - NOME = {self.nome} - CARGO = {self.cargo} - SALARIO = {self.salario}"
   

engine = create_engine("sqlite:///empresa.db")

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)


#Função para cadastrar os departamentos
def cadastrar_departamento():
    nome_departamento = input("Digite o nome do departamento: ").strip().capitalize()

    with Session() as session:
        try:
            #Como criar um objeto - criar um departamento
            departamento = Departamento(nome=nome_departamento)
            #adicionar no banco
            session.add(departamento)
            #salvar no banco
            session.commit()
            print("Departamento criado com sucesso!")
        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")

#Chamar a função
# cadastrar_departamento()

def cadastrar_funcionario():
    nome_func = input("Digite o nome do funcionario: ").strip().capitalize()
    cargo_func = input(f"Digite o cargo do funcionario {nome_func}: ").capitalize()
    salario_func = float(input(f"Digite o salario do funcionario {nome_func}: "))

    buscar_departamento = input(f"Digite o nome do departamento do funcionario {nome_func}: ").strip().capitalize()

    with Session() as session:
        try:
            #Como buscar um valor no banco usando sqlalchemy
            departamento = session.query(Departamento).filter_by(nome=buscar_departamento).first()
            if departamento == None:
                print("Não encontrei nenhum departamento com esse nome.")
                return
            else:
                #Opções A - cadastrar no relacionamento
                funcionario = Funcionario(nome=nome_func, cargo=cargo_func, salario=salario_func, departamento=departamento)
                #Opções B - cadastrar no relacionamento
                # funcionario = Funcionario(nome=nome_func, cargo=cargo_func, salario=salario_func)
                # departamento.funcionarios.append(funcionario)
                session.add(funcionario)
                session.commit()
                print(f"Funcionario cadastrado com sucesso!")
        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")


# cadastrar_funcionario()

def listar_departamentos():
    with Session() as session:
        try:
            #Buscar todos os departamentos
            departamentos = session.query(Departamento).all()
            for d in departamentos:
                print(f"\n{d}")
                for funcionario in d.funcionarios:
                    print(funcionario)

            # De funcionario > departamento
            funcionarios = session.query(Funcionario).all()
            print()
            for func in funcionarios:
                print(f"{func.nome} - {func.departamento.nome}")

        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")
# listar_departamentos()
#Atividade - Função para listar os funcionario com salario maior que 5 mil


def listar_func_salario():
    with Session() as session:
        try:
            funcionarios = session.query(Funcionario).filter(Funcionario.salario > 5000, Funcionario.departamento_id).all()
            for func in funcionarios:
                print(f"{func.nome} - {func.salario} - {func.departamento.nome}")
        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")

# listar_func_salario()

#Atualizar um funcionario

def atualizar_funcinario():
    with Session() as session:
        try:
            #pedir as informções do funcionario
            nome_funcionario = input("Digite o nome do funcionario: ").strip().capitalize()
            novo_departamento = input("Digite o nome novo do departamento: ").strip().capitalize()
            novo_cargo = input(f"Digite  o novo cargo do funcionario : {nome_funcionario}").strip().capitalize()
            novo_salario = Float(input("Digite o novo salario do funcionario"))

            #Buscar o funcionario e departamento no banco

            funcionario = session.query(Funcionario).filter_by(nome=nome_funcionario).first()
            departamento = session.query(Departamento).filter_by(nome=novo_departamento).first()

            #Atualizar o funcionario
            funcionario.cargo = novo_cargo
            funcionario.salario = novo_salario
            funcionario.departamento = departamento
            #salvar banco
            session.commit()
            print("Funcionario atualizada com sucesso/n")
            listar_departamentos()

        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")