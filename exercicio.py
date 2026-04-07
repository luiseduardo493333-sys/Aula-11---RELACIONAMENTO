# instalar: pip install sqlalchemy

from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

Base = declarative_base()

# TABELA RESTAURANTE
class Restaurante(Base):
    __tablename__ = "restaurantes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    cidade = Column(String(100), nullable=False)

    pratos = relationship("Prato", back_populates="restaurante")

    def __repr__(self):
        return f"Restaurante: ID={self.id} - NOME={self.nome} - CIDADE={self.cidade}"
    
# TABELA PRATO
class Prato(Base):
    __tablename__ = "pratos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    preco = Column(Float, nullable=False)

    restaurante_id = Column(Integer, ForeignKey("restaurantes.id"))

    restaurante = relationship("Restaurante", back_populates="pratos")

    def __repr__(self):
        return f"Prato: ID={self.id} - NOME={self.nome} - PREÇO={self.preco}"
    

engine = create_engine("sqlite:///restaurante.db")
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)


def cadastrar_restaurante():
    nome = input("Nome do restaurante: ").strip().capitalize()
    cidade = input("Cidade: ").strip().capitalize()

    with Session() as session:
        try:
            restaurante = Restaurante(nome=nome, cidade=cidade)
            session.add(restaurante)
            session.commit()
            print("Restaurante cadastrado com sucesso!")
        except Exception as e:
            session.rollback()
            print(f"Erro: {e}")

def cadastrar_prato():
    nome = input("Nome do prato: ").strip().capitalize()
    preco = float(input("Preço: "))
    nome_restaurante = input("Nome do restaurante: ").strip().capitalize()

    with Session() as session:
        try:
            restaurante = session.query(Restaurante).filter_by(nome=nome_restaurante).first()

            if restaurante is None:
                print("Restaurante não encontrado!")
                return

            prato = Prato(nome=nome, preco=preco, restaurante=restaurante)
            session.add(prato)
            session.commit()
            print("Prato cadastrado com sucesso!")

        except Exception as e:
            session.rollback()
            print(f"Erro: {e}")

    with Session() as session:
        try:
            restaurantes = session.query(Restaurante).all()

            for r in restaurantes:
                print(f"\n{r}")
                for prato in r.pratos:
                    print(prato)

        except Exception as e:
            print(f"Erro: {e}")


# =========================
# EXTRA (atividade)
# =========================
def listar_pratos_caros():
    with Session() as session:
        try:
            pratos = session.query(Prato).filter(Prato.preco > 50).all()

            print("\nPratos acima de R$50:")
            for p in pratos:
                print(f"{p.nome} - R${p.preco} - Restaurante: {p.restaurante.nome}")

        except Exception as e:
            print(f"Erro: {e}")