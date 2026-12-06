"""Configurações gerais do sistema."""
import sys
from pathlib import Path

# Como programa (.exe) a pasta de dados fica ao lado do executável; no código-fonte,
# na raiz do projeto.
if getattr(sys, "frozen", False):
    RAIZ = Path(sys.executable).resolve().parent
else:
    RAIZ = Path(__file__).resolve().parent.parent
PASTA_DADOS = RAIZ / "data"
ARQUIVO_BANCO = PASTA_DADOS / "lanchonete.db"

NOME_APP = "Lanchonete - Registro de Vendas"
