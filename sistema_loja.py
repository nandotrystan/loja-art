import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import json

class SistemaLojaArtesanato:
    def __init__(self, db_name='loja_artesanato.db'):
        self.db_name = db_name
        self.criar_tabelas()
    
    def criar_tabelas(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Tabela de produtos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                descricao TEXT,
                categoria TEXT,
                preco_compra REAL NOT NULL,
                preco_venda REAL NOT NULL,
                quantidade_estoque INTEGER DEFAULT 0,
                fornecedor TEXT,
                data_cadastro DATE DEFAULT CURRENT_DATE
            )
        ''')
        
        # Tabela de compras
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS compras (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto_id INTEGER,
                quantidade INTEGER NOT NULL,
                preco_unitario REAL NOT NULL,
                data_compra DATE DEFAULT CURRENT_DATE,
                fornecedor TEXT,
                FOREIGN KEY (produto_id) REFERENCES produtos (id)
            )
        ''')
        
        # Tabela de vendas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS vendas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto_id INTEGER,
                quantidade INTEGER NOT NULL,
                preco_unitario REAL NOT NULL,
                data_venda DATE DEFAULT CURRENT_DATE,
                cliente TEXT,
                FOREIGN KEY (produto_id) REFERENCES produtos (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def adicionar_produto(self, nome, descricao, categoria, preco_compra, preco_venda, quantidade, fornecedor):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO produtos (nome, descricao, categoria, preco_compra, preco_venda, quantidade_estoque, fornecedor)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (nome, descricao, categoria, preco_compra, preco_venda, quantidade, fornecedor))
        
        conn.commit()
        conn.close()
        print(f"Produto '{nome}' adicionado com sucesso!")
    
    def registrar_compra(self, produto_id, quantidade, preco_unitario, fornecedor):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Registrar a compra
        cursor.execute('''
            INSERT INTO compras (produto_id, quantidade, preco_unitario, fornecedor)
            VALUES (?, ?, ?, ?)
        ''', (produto_id, quantidade, preco_unitario, fornecedor))
        
        # Atualizar estoque
        cursor.execute('''
            UPDATE produtos 
            SET quantidade_estoque = quantidade_estoque + ?
            WHERE id = ?
        ''', (quantidade, produto_id))
        
        conn.commit()
        conn.close()
        print(f"Compra registrada para produto ID {produto_id}")
    
    def registrar_venda(self, produto_id, quantidade, cliente=""):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Verificar estoque
        cursor.execute('SELECT quantidade_estoque, preco_venda FROM produtos WHERE id = ?', (produto_id,))
        resultado = cursor.fetchone()
        
        if not resultado:
            print("Produto não encontrado!")
            return False
        
        estoque_atual, preco_venda = resultado
        
        if estoque_atual < quantidade:
            print(f"Estoque insuficiente! Disponível: {estoque_atual}")
            return False
        
        # Registrar venda
        cursor.execute('''
            INSERT INTO vendas (produto_id, quantidade, preco_unitario, cliente)
            VALUES (?, ?, ?, ?)
        ''', (produto_id, quantidade, preco_venda, cliente))
        
        # Atualizar estoque
        cursor.execute('''
            UPDATE produtos 
            SET quantidade_estoque = quantidade_estoque - ?
            WHERE id = ?
        ''', (quantidade, produto_id))
        
        valor_total = quantidade * preco_venda
        conn.commit()
        conn.close()
        print(f"Venda registrada! Total: R$ {valor_total:.2f}")
        return True
    
    def listar_produtos(self):
        conn = sqlite3.connect(self.db_name)
        df = pd.read_sql_query('''
            SELECT p.*, 
                   (p.preco_venda - p.preco_compra) as lucro_unitario,
                   (p.preco_venda - p.preco_compra) * p.quantidade_estoque as lucro_total_estoque
            FROM produtos p
            ORDER BY p.nome
        ''', conn)
        conn.close()
        return df
    
    def gerar_relatorio_vendas(self, dias=30):
        conn = sqlite3.connect(self.db_name)
        
        data_inicio = (datetime.now() - timedelta(days=dias)).strftime('%Y-%m-%d')
        
        # Relatório de vendas por período
        df_vendas = pd.read_sql_query('''
            SELECT v.data_venda, p.nome, v.quantidade, v.preco_unitario,
                   (v.quantidade * v.preco_unitario) as total_venda,
                   (v.preco_unitario - p.preco_compra) * v.quantidade as lucro
            FROM vendas v
            JOIN produtos p ON v.produto_id = p.id
            WHERE v.data_venda >= ?
            ORDER BY v.data_venda DESC
        ''', conn, params=(data_inicio,))
        
        # Resumo geral
        df_resumo = pd.read_sql_query('''
            SELECT 
                COUNT(*) as total_vendas,
                SUM(v.quantidade * v.preco_unitario) as receita_total,
                SUM((v.preco_unitario - p.preco_compra) * v.quantidade) as lucro_total
            FROM vendas v
            JOIN produtos p ON v.produto_id = p.id
            WHERE v.data_venda >= ?
        ''', conn, params=(data_inicio,))
        
        conn.close()
        return df_vendas, df_resumo
    
    def gerar_relatorio_estoque(self):
        conn = sqlite3.connect(self.db_name)
        df = pd.read_sql_query('''
            SELECT 
                nome,
                categoria,
                quantidade_estoque,
                preco_compra,
                preco_venda,
                (preco_venda - preco_compra) as margem_unitaria,
                quantidade_estoque * preco_compra as valor_total_compra,
                quantidade_estoque * preco_venda as valor_total_venda
            FROM produtos
            ORDER BY quantidade_estoque ASC
        ''', conn)
        conn.close()
        return df
    
    def criar_grafico_vendas_por_categoria(self, dias=30):
        conn = sqlite3.connect(self.db_name)
        data_inicio = (datetime.now() - timedelta(days=dias)).strftime('%Y-%m-%d')
        
        df = pd.read_sql_query('''
            SELECT p.categoria, SUM(v.quantidade * v.preco_unitario) as total_vendas
            FROM vendas v
            JOIN produtos p ON v.produto_id = p.id
            WHERE v.data_venda >= ?
            GROUP BY p.categoria
            ORDER BY total_vendas DESC
        ''', conn, params=(data_inicio,))
        
        conn.close()
        
        plt.figure(figsize=(10, 6))
        plt.bar(df['categoria'], df['total_vendas'])
        plt.title(f'Vendas por Categoria (Últimos {dias} dias)')
        plt.xlabel('Categoria')
        plt.ylabel('Total de Vendas (R$)')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('vendas_por_categoria.png')
        plt.show()
    
    def criar_grafico_estoque_baixo(self, limite=5):
        df_estoque = self.gerar_relatorio_estoque()
        df_baixo = df_estoque[df_estoque['quantidade_estoque'] <= limite]
        
        if not df_baixo.empty:
            plt.figure(figsize=(10, 6))
            plt.bar(df_baixo['nome'], df_baixo['quantidade_estoque'])
            plt.title('Produtos com Estoque Baixo')
            plt.xlabel('Produto')
            plt.ylabel('Quantidade em Estoque')
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig('estoque_baixo.png')
            plt.show()
        else:
            print("Nenhum produto com estoque baixo!")
    
    def buscar_produto_por_nome(self, nome):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM produtos WHERE nome LIKE ?
        ''', (f'%{nome}%',))
        resultados = cursor.fetchall()
        conn.close()
        return resultados

# Exemplo de uso
def menu_principal():
    sistema = SistemaLojaArtesanato()
    
    while True:
        print("\n=== SISTEMA LOJA DE ARTESANATO ===")
        print("1. Adicionar Produto")
        print("2. Registrar Compra")
        print("3. Registrar Venda")
        print("4. Listar Produtos")
        print("5. Relatório de Vendas")
        print("6. Relatório de Estoque")
        print("7. Gráfico Vendas por Categoria")
        print("8. Gráfico Estoque Baixo")
        print("9. Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == '1':
            nome = input("Nome do produto: ")
            descricao = input("Descrição: ")
            categoria = input("Categoria: ")
            preco_compra = float(input("Preço de compra: "))
            preco_venda = float(input("Preço de venda: "))
            quantidade = int(input("Quantidade inicial: "))
            fornecedor = input("Fornecedor: ")
            sistema.adicionar_produto(nome, descricao, categoria, preco_compra, preco_venda, quantidade, fornecedor)
        
        elif opcao == '2':
            produto_id = int(input("ID do produto: "))
            quantidade = int(input("Quantidade: "))
            preco_unitario = float(input("Preço unitário: "))
            fornecedor = input("Fornecedor: ")
            sistema.registrar_compra(produto_id, quantidade, preco_unitario, fornecedor)
        
        elif opcao == '3':
            produto_id = int(input("ID do produto: "))
            quantidade = int(input("Quantidade: "))
            cliente = input("Cliente (opcional): ")
            sistema.registrar_venda(produto_id, quantidade, cliente)
        
        elif opcao == '4':
            df = sistema.listar_produtos()
            print("\n=== LISTA DE PRODUTOS ===")
            print(df.to_string(index=False))
        
        elif opcao == '5':
            dias = int(input("Período em dias (padrão 30): ") or 30)
            df_vendas, df_resumo = sistema.gerar_relatorio_vendas(dias)
            print("\n=== RELATÓRIO DE VENDAS ===")
            print(df_vendas.to_string(index=False))
            print("\n=== RESUMO ===")
            print(df_resumo.to_string(index=False))
        
        elif opcao == '6':
            df = sistema.gerar_relatorio_estoque()
            print("\n=== RELATÓRIO DE ESTOQUE ===")
            print(df.to_string(index=False))
        
        elif opcao == '7':
            dias = int(input("Período em dias (padrão 30): ") or 30)
            sistema.criar_grafico_vendas_por_categoria(dias)
        
        elif opcao == '8':
            limite = int(input("Limite para estoque baixo (padrão 5): ") or 5)
            sistema.criar_grafico_estoque_baixo(limite)
        
        elif opcao == '9':
            print("Saindo do sistema...")
            break
        
        else:
            print("Opção inválida!")

def obter_produtos_mais_vendidos(self, periodo_dias=30, limite=10):
    conn = sqlite3.connect(self.db_name)
    
    data_inicio = (datetime.now() - timedelta(days=periodo_dias)).strftime('%Y-%m-%d')
    
    query = '''
        SELECT 
            p.nome,
            p.categoria,
            SUM(v.quantidade) as quantidade_total,
            SUM(v.quantidade * v.preco_unitario) as receita_total,
            SUM(v.quantidade * (v.preco_unitario - p.preco_compra)) as lucro_total
        FROM vendas v
        JOIN produtos p ON v.produto_id = p.id
        WHERE v.data_venda >= ?
        GROUP BY p.id, p.nome, p.categoria
        ORDER BY quantidade_total DESC
        LIMIT ?
    '''
    
    df = pd.read_sql_query(query, conn, params=(data_inicio, limite))
    conn.close()
    
    return df

if __name__ == "__main__":
    menu_principal()