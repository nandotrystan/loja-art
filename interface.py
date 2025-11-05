import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
import sqlite3
from sistema_loja import SistemaLojaArtesanato
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd
from datetime import datetime, timedelta
import csv

class InterfaceLoja:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Loja de Artesanato")
        self.root.geometry("1200x700")
        
        self.sistema = SistemaLojaArtesanato()
        
        self.criar_menu()
        self.criar_abas()
        
    def criar_menu(self):
        menubar = tk.Menu(self.root)
        
        # Menu Arquivo
        menu_arquivo = tk.Menu(menubar, tearoff=0)
        menu_arquivo.add_command(label="Exportar Dados", command=self.exportar_dados)
        menu_arquivo.add_separator()
        menu_arquivo.add_command(label="Sair", command=self.root.quit)
        menubar.add_cascade(label="Arquivo", menu=menu_arquivo)
        
        # Menu Relatórios
        menu_relatorios = tk.Menu(menubar, tearoff=0)
        menu_relatorios.add_command(label="Relatório de Vendas", command=self.mostrar_relatorio_vendas)
        menu_relatorios.add_command(label="Relatório de Estoque", command=self.mostrar_relatorio_estoque)
        menu_relatorios.add_command(label="Produtos Mais Vendidos", command=self.mostrar_aba_produtos_mais_vendidos)
        menubar.add_cascade(label="Relatórios", menu=menu_relatorios)
        
        self.root.config(menu=menubar)
    
    def criar_abas(self):
        # Criando notebook (abas)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Aba Produtos
        self.aba_produtos = ttk.Frame(self.notebook)
        self.notebook.add(self.aba_produtos, text="Produtos")
        self.criar_aba_produtos()
        
        # Aba Compras
        self.aba_compras = ttk.Frame(self.notebook)
        self.notebook.add(self.aba_compras, text="Compras")
        self.criar_aba_compras()
        
        # Aba Vendas
        self.aba_vendas = ttk.Frame(self.notebook)
        self.notebook.add(self.aba_vendas, text="Vendas")
        self.criar_aba_vendas()
        
        # NOVA ABA: Produtos Mais Vendidos
        self.aba_mais_vendidos = ttk.Frame(self.notebook)
        self.notebook.add(self.aba_mais_vendidos, text="Mais Vendidos")
        self.criar_aba_mais_vendidos()
        
        # Aba Dashboard
        self.aba_dashboard = ttk.Frame(self.notebook)
        self.notebook.add(self.aba_dashboard, text="Dashboard")
        self.criar_aba_dashboard()
    
    def criar_aba_produtos(self):
        # Frame para adicionar produto
        frame_adicionar = ttk.LabelFrame(self.aba_produtos, text="Adicionar Produto", padding=10)
        frame_adicionar.pack(fill='x', padx=5, pady=5)
        
        # Campos do formulário
        ttk.Label(frame_adicionar, text="Nome:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.entry_nome = ttk.Entry(frame_adicionar, width=30)
        self.entry_nome.grid(row=0, column=1, padx=5, pady=2)
        
        ttk.Label(frame_adicionar, text="Descrição:").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        self.entry_descricao = ttk.Entry(frame_adicionar, width=30)
        self.entry_descricao.grid(row=1, column=1, padx=5, pady=2)
        
        ttk.Label(frame_adicionar, text="Categoria:").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        self.entry_categoria = ttk.Entry(frame_adicionar, width=30)
        self.entry_categoria.grid(row=2, column=1, padx=5, pady=2)
        
        ttk.Label(frame_adicionar, text="Preço Compra:").grid(row=3, column=0, sticky='w', padx=5, pady=2)
        self.entry_preco_compra = ttk.Entry(frame_adicionar, width=30)
        self.entry_preco_compra.grid(row=3, column=1, padx=5, pady=2)
        
        ttk.Label(frame_adicionar, text="Preço Venda:").grid(row=4, column=0, sticky='w', padx=5, pady=2)
        self.entry_preco_venda = ttk.Entry(frame_adicionar, width=30)
        self.entry_preco_venda.grid(row=4, column=1, padx=5, pady=2)
        
        ttk.Label(frame_adicionar, text="Quantidade:").grid(row=5, column=0, sticky='w', padx=5, pady=2)
        self.entry_quantidade = ttk.Entry(frame_adicionar, width=30)
        self.entry_quantidade.grid(row=5, column=1, padx=5, pady=2)
        
        ttk.Label(frame_adicionar, text="Fornecedor:").grid(row=6, column=0, sticky='w', padx=5, pady=2)
        self.entry_fornecedor = ttk.Entry(frame_adicionar, width=30)
        self.entry_fornecedor.grid(row=6, column=1, padx=5, pady=2)
        
        btn_adicionar = ttk.Button(frame_adicionar, text="Adicionar Produto", command=self.adicionar_produto)
        btn_adicionar.grid(row=7, column=0, columnspan=2, pady=10)
        
        # Frame para listar produtos
        frame_lista = ttk.LabelFrame(self.aba_produtos, text="Lista de Produtos", padding=10)
        frame_lista.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Treeview para mostrar produtos
        colunas = ('ID', 'Nome', 'Categoria', 'Preço Compra', 'Preço Venda', 'Estoque', 'Fornecedor')
        self.tree_produtos = ttk.Treeview(frame_lista, columns=colunas, show='headings', height=15)
        
        for col in colunas:
            self.tree_produtos.heading(col, text=col)
            self.tree_produtos.column(col, width=100)
        
        self.tree_produtos.pack(fill='both', expand=True)
        
        # Botão para atualizar lista
        btn_atualizar = ttk.Button(frame_lista, text="Atualizar Lista", command=self.carregar_produtos)
        btn_atualizar.pack(pady=5)
        
        self.carregar_produtos()
    
    def criar_aba_compras(self):
        frame_compra = ttk.LabelFrame(self.aba_compras, text="Registrar Compra", padding=10)
        frame_compra.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(frame_compra, text="Produto ID:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.entry_compra_produto_id = ttk.Entry(frame_compra, width=30)
        self.entry_compra_produto_id.grid(row=0, column=1, padx=5, pady=2)
        
        ttk.Label(frame_compra, text="Quantidade:").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        self.entry_compra_quantidade = ttk.Entry(frame_compra, width=30)
        self.entry_compra_quantidade.grid(row=1, column=1, padx=5, pady=2)
        
        ttk.Label(frame_compra, text="Preço Unitário:").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        self.entry_compra_preco = ttk.Entry(frame_compra, width=30)
        self.entry_compra_preco.grid(row=2, column=1, padx=5, pady=2)
        
        ttk.Label(frame_compra, text="Fornecedor:").grid(row=3, column=0, sticky='w', padx=5, pady=2)
        self.entry_compra_fornecedor = ttk.Entry(frame_compra, width=30)
        self.entry_compra_fornecedor.grid(row=3, column=1, padx=5, pady=2)
        
        btn_registrar_compra = ttk.Button(frame_compra, text="Registrar Compra", command=self.registrar_compra)
        btn_registrar_compra.grid(row=4, column=0, columnspan=2, pady=10)
    
    def criar_aba_vendas(self):
        frame_venda = ttk.LabelFrame(self.aba_vendas, text="Registrar Venda", padding=10)
        frame_venda.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(frame_venda, text="Produto ID:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.entry_venda_produto_id = ttk.Entry(frame_venda, width=30)
        self.entry_venda_produto_id.grid(row=0, column=1, padx=5, pady=2)
        
        ttk.Label(frame_venda, text="Quantidade:").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        self.entry_venda_quantidade = ttk.Entry(frame_venda, width=30)
        self.entry_venda_quantidade.grid(row=1, column=1, padx=5, pady=2)
        
        ttk.Label(frame_venda, text="Cliente:").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        self.entry_venda_cliente = ttk.Entry(frame_venda, width=30)
        self.entry_venda_cliente.grid(row=2, column=1, padx=5, pady=2)
        
        btn_registrar_venda = ttk.Button(frame_venda, text="Registrar Venda", command=self.registrar_venda)
        btn_registrar_venda.grid(row=3, column=0, columnspan=2, pady=10)
        
        # Frame para histórico de vendas
        frame_historico = ttk.LabelFrame(self.aba_vendas, text="Histórico de Vendas", padding=10)
        frame_historico.pack(fill='both', expand=True, padx=5, pady=5)
        
        colunas_vendas = ('ID', 'Produto', 'Quantidade', 'Preço Unitário', 'Total', 'Data', 'Cliente')
        self.tree_vendas = ttk.Treeview(frame_historico, columns=colunas_vendas, show='headings', height=10)
        
        for col in colunas_vendas:
            self.tree_vendas.heading(col, text=col)
            self.tree_vendas.column(col, width=100)
        
        self.tree_vendas.pack(fill='both', expand=True)
        
        btn_atualizar_vendas = ttk.Button(frame_historico, text="Atualizar Histórico", command=self.carregar_vendas)
        btn_atualizar_vendas.pack(pady=5)
        
        self.carregar_vendas()
    
    def criar_aba_mais_vendidos(self):
        # Frame de controles
        frame_controles = ttk.LabelFrame(self.aba_mais_vendidos, text="Filtros e Controles", padding=10)
        frame_controles.pack(fill='x', padx=5, pady=5)
        
        # Período
        ttk.Label(frame_controles, text="Período (dias):").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.entry_periodo_vendas = ttk.Entry(frame_controles, width=10)
        self.entry_periodo_vendas.insert(0, "30")
        self.entry_periodo_vendas.grid(row=0, column=1, padx=5, pady=2)
        
        # Limite de produtos no ranking
        ttk.Label(frame_controles, text="Top N produtos:").grid(row=0, column=2, sticky='w', padx=5, pady=2)
        self.entry_top_n = ttk.Entry(frame_controles, width=10)
        self.entry_top_n.insert(0, "10")
        self.entry_top_n.grid(row=0, column=3, padx=5, pady=2)
        
        # Botões
        btn_gerar = ttk.Button(frame_controles, text="Gerar Relatório", command=self.gerar_relatorio_mais_vendidos)
        btn_gerar.grid(row=0, column=4, padx=10, pady=2)
        
        btn_exportar = ttk.Button(frame_controles, text="Exportar para CSV", command=self.exportar_mais_vendidos)
        btn_exportar.grid(row=0, column=5, padx=5, pady=2)
        
        btn_grafico = ttk.Button(frame_controles, text="Gerar Gráfico", command=self.gerar_grafico_mais_vendidos)
        btn_grafico.grid(row=0, column=6, padx=5, pady=2)
        
        # Frame para dados
        frame_dados = ttk.Frame(self.aba_mais_vendidos)
        frame_dados.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Treeview para produtos mais vendidos
        colunas = ('Posição', 'Produto', 'Categoria', 'Quantidade Vendida', 'Receita Total', 'Lucro Total', 'Média Diária')
        self.tree_mais_vendidos = ttk.Treeview(frame_dados, columns=colunas, show='headings', height=15)
        
        # Configurar colunas
        larguras = [80, 200, 120, 120, 120, 120, 100]
        for i, col in enumerate(colunas):
            self.tree_mais_vendidos.heading(col, text=col)
            self.tree_mais_vendidos.column(col, width=larguras[i])
        
        # Scrollbars
        scroll_y = ttk.Scrollbar(frame_dados, orient='vertical', command=self.tree_mais_vendidos.yview)
        scroll_x = ttk.Scrollbar(frame_dados, orient='horizontal', command=self.tree_mais_vendidos.xview)
        self.tree_mais_vendidos.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        
        self.tree_mais_vendidos.pack(side='left', fill='both', expand=True)
        scroll_y.pack(side='right', fill='y')
        scroll_x.pack(side='bottom', fill='x')
        
        # Frame para gráfico
        self.frame_grafico_mais_vendidos = ttk.LabelFrame(self.aba_mais_vendidos, text="Gráfico dos Mais Vendidos", padding=10)
        self.frame_grafico_mais_vendidos.pack(fill='both', expand=True, padx=5, pady=5)
    
    def criar_aba_dashboard(self):
        # Frame para gráficos
        frame_graficos = ttk.LabelFrame(self.aba_dashboard, text="Gráficos e Estatísticas", padding=10)
        frame_graficos.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Botões para gerar gráficos
        btn_grafico_vendas = ttk.Button(frame_graficos, text="Vendas por Categoria", 
                                      command=self.gerar_grafico_vendas)
        btn_grafico_vendas.pack(pady=5)
        
        btn_grafico_estoque = ttk.Button(frame_graficos, text="Estoque Baixo", 
                                       command=self.gerar_grafico_estoque)
        btn_grafico_estoque.pack(pady=5)
        
        # Área para mostrar gráficos
        self.frame_grafico = ttk.Frame(frame_graficos)
        self.frame_grafico.pack(fill='both', expand=True, pady=10)
    
    def adicionar_produto(self):
        try:
            nome = self.entry_nome.get()
            descricao = self.entry_descricao.get()
            categoria = self.entry_categoria.get()
            preco_compra = float(self.entry_preco_compra.get())
            preco_venda = float(self.entry_preco_venda.get())
            quantidade = int(self.entry_quantidade.get())
            fornecedor = self.entry_fornecedor.get()
            
            self.sistema.adicionar_produto(nome, descricao, categoria, preco_compra, preco_venda, quantidade, fornecedor)
            messagebox.showinfo("Sucesso", "Produto adicionado com sucesso!")
            self.limpar_campos_produto()
            self.carregar_produtos()
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, preencha todos os campos corretamente!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao adicionar produto: {str(e)}")
    
    def registrar_compra(self):
        try:
            produto_id = int(self.entry_compra_produto_id.get())
            quantidade = int(self.entry_compra_quantidade.get())
            preco_unitario = float(self.entry_compra_preco.get())
            fornecedor = self.entry_compra_fornecedor.get()
            
            self.sistema.registrar_compra(produto_id, quantidade, preco_unitario, fornecedor)
            messagebox.showinfo("Sucesso", "Compra registrada com sucesso!")
            self.limpar_campos_compra()
            self.carregar_produtos()
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, preencha todos os campos corretamente!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao registrar compra: {str(e)}")
    
    def registrar_venda(self):
        try:
            produto_id = int(self.entry_venda_produto_id.get())
            quantidade = int(self.entry_venda_quantidade.get())
            cliente = self.entry_venda_cliente.get()
            
            sucesso = self.sistema.registrar_venda(produto_id, quantidade, cliente)
            if sucesso:
                messagebox.showinfo("Sucesso", "Venda registrada com sucesso!")
                self.limpar_campos_venda()
                self.carregar_produtos()
                self.carregar_vendas()
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, preencha todos os campos corretamente!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao registrar venda: {str(e)}")
    
    def carregar_produtos(self):
        # Limpar treeview
        for item in self.tree_produtos.get_children():
            self.tree_produtos.delete(item)
        
        df = self.sistema.listar_produtos()
        for _, row in df.iterrows():
            self.tree_produtos.insert('', 'end', values=(
                row['id'], row['nome'], row['categoria'], 
                f"R$ {row['preco_compra']:.2f}", f"R$ {row['preco_venda']:.2f}",
                row['quantidade_estoque'], row['fornecedor']
            ))
    
    def carregar_vendas(self):
        for item in self.tree_vendas.get_children():
            self.tree_vendas.delete(item)
        
        conn = sqlite3.connect(self.sistema.db_name)
        df = pd.read_sql_query('''
            SELECT v.id, p.nome, v.quantidade, v.preco_unitario, 
                   (v.quantidade * v.preco_unitario) as total, 
                   v.data_venda, v.cliente
            FROM vendas v
            JOIN produtos p ON v.produto_id = p.id
            ORDER BY v.data_venda DESC
            LIMIT 50
        ''', conn)
        conn.close()
        
        for _, row in df.iterrows():
            self.tree_vendas.insert('', 'end', values=(
                row['id'], row['nome'], row['quantidade'],
                f"R$ {row['preco_unitario']:.2f}", f"R$ {row['total']:.2f}",
                row['data_venda'], row['cliente']
            ))
    
    def gerar_relatorio_mais_vendidos(self):
        try:
            periodo = int(self.entry_periodo_vendas.get())
            top_n = int(self.entry_top_n.get())
            
            # Limpar treeview
            for item in self.tree_mais_vendidos.get_children():
                self.tree_mais_vendidos.delete(item)
            
            # Buscar dados
            df_mais_vendidos = self.obter_produtos_mais_vendidos(periodo, top_n)
            
            # Preencher treeview
            for pos, (_, row) in enumerate(df_mais_vendidos.iterrows(), 1):
                media_diaria = row['quantidade_total'] / periodo
                self.tree_mais_vendidos.insert('', 'end', values=(
                    pos,
                    row['nome'],
                    row['categoria'],
                    row['quantidade_total'],
                    f"R$ {row['receita_total']:.2f}",
                    f"R$ {row['lucro_total']:.2f}",
                    f"{media_diaria:.1f}/dia"
                ))
            
            messagebox.showinfo("Sucesso", f"Relatório gerado para os últimos {periodo} dias!")
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar relatório: {str(e)}")
    
    def obter_produtos_mais_vendidos(self, periodo_dias, limite=10):
        conn = sqlite3.connect(self.sistema.db_name)
        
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
    
    def gerar_grafico_mais_vendidos(self):
        try:
            periodo = int(self.entry_periodo_vendas.get())
            top_n = int(self.entry_top_n.get())
            
            # Limpar frame do gráfico
            for widget in self.frame_grafico_mais_vendidos.winfo_children():
                widget.destroy()
            
            df_mais_vendidos = self.obter_produtos_mais_vendidos(periodo, top_n)
            
            if df_mais_vendidos.empty:
                messagebox.showwarning("Aviso", "Nenhum dado encontrado para o período selecionado!")
                return
            
            # Criar gráfico
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
            
            # Gráfico 1: Quantidade vendida
            produtos = df_mais_vendidos['nome'].str[:20]  # Limitar tamanho do nome
            quantidades = df_mais_vendidos['quantidade_total']
            
            bars1 = ax1.bar(produtos, quantidades, color='skyblue', edgecolor='black')
            ax1.set_title(f'Top {top_n} Produtos Mais Vendidos\n(Últimos {periodo} dias)')
            ax1.set_xlabel('Produtos')
            ax1.set_ylabel('Quantidade Vendida')
            ax1.tick_params(axis='x', rotation=45)
            
            # Adicionar valores nas barras
            for bar in bars1:
                height = bar.get_height()
                ax1.text(bar.get_x() + bar.get_width()/2., height,
                        f'{int(height)}', ha='center', va='bottom')
            
            # Gráfico 2: Receita por produto
            receitas = df_mais_vendidos['receita_total']
            bars2 = ax2.bar(produtos, receitas, color='lightgreen', edgecolor='black')
            ax2.set_title(f'Receita por Produto\n(Últimos {periodo} dias)')
            ax2.set_xlabel('Produtos')
            ax2.set_ylabel('Receita (R$)')
            ax2.tick_params(axis='x', rotation=45)
            
            # Adicionar valores nas barras
            for bar in bars2:
                height = bar.get_height()
                ax2.text(bar.get_x() + bar.get_width()/2., height,
                        f'R$ {height:.0f}', ha='center', va='bottom')
            
            plt.tight_layout()
            
            # Embed no Tkinter
            canvas = FigureCanvasTkAgg(fig, self.frame_grafico_mais_vendidos)
            canvas.draw()
            canvas.get_tk_widget().pack(fill='both', expand=True)
            
            # Botão para salvar gráfico
            btn_salvar_grafico = ttk.Button(self.frame_grafico_mais_vendidos, 
                                          text="Salvar Gráfico como PNG", 
                                          command=lambda: self.salvar_grafico(fig))
            btn_salvar_grafico.pack(pady=5)
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar gráfico: {str(e)}")
    
    def exportar_mais_vendidos(self):
        try:
            periodo = int(self.entry_periodo_vendas.get())
            top_n = int(self.entry_top_n.get())
            
            df_mais_vendidos = self.obter_produtos_mais_vendidos(periodo, top_n)
            
            if df_mais_vendidos.empty:
                messagebox.showwarning("Aviso", "Nenhum dado para exportar!")
                return
            
            # Solicitar local para salvar
            arquivo = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx"), ("All files", "*.*")],
                title="Exportar Produtos Mais Vendidos"
            )
            
            if arquivo:
                if arquivo.endswith('.xlsx'):
                    # Exportar para Excel
                    df_mais_vendidos.to_excel(arquivo, index=False, sheet_name=f'Top_{top_n}_Vendas')
                else:
                    # Exportar para CSV
                    df_mais_vendidos.to_csv(arquivo, index=False, encoding='utf-8')
                
                messagebox.showinfo("Sucesso", f"Dados exportados com sucesso!\n{arquivo}")
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao exportar dados: {str(e)}")
    
    def salvar_grafico(self, fig):
        try:
            arquivo = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")],
                title="Salvar Gráfico"
            )
            
            if arquivo:
                fig.savefig(arquivo, dpi=300, bbox_inches='tight')
                messagebox.showinfo("Sucesso", f"Gráfico salvo em:\n{arquivo}")
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar gráfico: {str(e)}")
    
    def exportar_dados(self):
        """Exportar todos os dados do sistema"""
        try:
            arquivo = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("CSV files", "*.csv"), ("All files", "*.*")],
                title="Exportar Todos os Dados"
            )
            
            if arquivo:
                conn = sqlite3.connect(self.sistema.db_name)
                
                with pd.ExcelWriter(arquivo, engine='openpyxl') as writer:
                    # Exportar produtos
                    df_produtos = pd.read_sql_query("SELECT * FROM produtos", conn)
                    df_produtos.to_excel(writer, sheet_name='Produtos', index=False)
                    
                    # Exportar vendas
                    df_vendas = pd.read_sql_query('''
                        SELECT v.*, p.nome as produto_nome 
                        FROM vendas v 
                        JOIN produtos p ON v.produto_id = p.id
                    ''', conn)
                    df_vendas.to_excel(writer, sheet_name='Vendas', index=False)
                    
                    # Exportar compras
                    df_compras = pd.read_sql_query('''
                        SELECT c.*, p.nome as produto_nome 
                        FROM compras c 
                        JOIN produtos p ON c.produto_id = p.id
                    ''', conn)
                    df_compras.to_excel(writer, sheet_name='Compras', index=False)
                
                conn.close()
                messagebox.showinfo("Sucesso", f"Todos os dados exportados para:\n{arquivo}")
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao exportar dados: {str(e)}")
    
    def mostrar_aba_produtos_mais_vendidos(self):
        """Navegar para a aba de produtos mais vendidos"""
        self.notebook.select(self.aba_mais_vendidos)
    
    def gerar_grafico_vendas(self):
        # Limpar frame do gráfico
        for widget in self.frame_grafico.winfo_children():
            widget.destroy()
        
        fig, ax = plt.subplots(figsize=(8, 5))
        self.sistema.criar_grafico_vendas_por_categoria(30)
        
        # Embed no Tkinter
        canvas = FigureCanvasTkAgg(fig, self.frame_grafico)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
    
    def gerar_grafico_estoque(self):
        for widget in self.frame_grafico.winfo_children():
            widget.destroy()
        
        fig, ax = plt.subplots(figsize=(8, 5))
        self.sistema.criar_grafico_estoque_baixo(5)
        
        canvas = FigureCanvasTkAgg(fig, self.frame_grafico)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
    
    def mostrar_relatorio_vendas(self):
        df_vendas, df_resumo = self.sistema.gerar_relatorio_vendas(30)
        
        janela_relatorio = tk.Toplevel(self.root)
        janela_relatorio.title("Relatório de Vendas")
        janela_relatorio.geometry("800x600")
        
        texto = tk.Text(janela_relatorio, wrap='none')
        scroll_x = ttk.Scrollbar(janela_relatorio, orient='horizontal', command=texto.xview)
        scroll_y = ttk.Scrollbar(janela_relatorio, orient='vertical', command=texto.yview)
        
        texto.configure(xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        texto.insert('end', "=== RELATÓRIO DE VENDAS (Últimos 30 dias) ===\n\n")
        texto.insert('end', df_vendas.to_string(index=False))
        texto.insert('end', "\n\n=== RESUMO ===\n\n")
        texto.insert('end', df_resumo.to_string(index=False))
        
        texto.pack(side='left', fill='both', expand=True)
        scroll_y.pack(side='right', fill='y')
        scroll_x.pack(side='bottom', fill='x')
    
    def mostrar_relatorio_estoque(self):
        df = self.sistema.gerar_relatorio_estoque()
        
        janela_relatorio = tk.Toplevel(self.root)
        janela_relatorio.title("Relatório de Estoque")
        janela_relatorio.geometry("800x600")
        
        texto = tk.Text(janela_relatorio, wrap='none')
        scroll_x = ttk.Scrollbar(janela_relatorio, orient='horizontal', command=texto.xview)
        scroll_y = ttk.Scrollbar(janela_relatorio, orient='vertical', command=texto.yview)
        
        texto.configure(xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        texto.insert('end', "=== RELATÓRIO DE ESTOQUE ===\n\n")
        texto.insert('end', df.to_string(index=False))
        
        texto.pack(side='left', fill='both', expand=True)
        scroll_y.pack(side='right', fill='y')
        scroll_x.pack(side='bottom', fill='x')
    
    def limpar_campos_produto(self):
        self.entry_nome.delete(0, 'end')
        self.entry_descricao.delete(0, 'end')
        self.entry_categoria.delete(0, 'end')
        self.entry_preco_compra.delete(0, 'end')
        self.entry_preco_venda.delete(0, 'end')
        self.entry_quantidade.delete(0, 'end')
        self.entry_fornecedor.delete(0, 'end')
    
    def limpar_campos_compra(self):
        self.entry_compra_produto_id.delete(0, 'end')
        self.entry_compra_quantidade.delete(0, 'end')
        self.entry_compra_preco.delete(0, 'end')
        self.entry_compra_fornecedor.delete(0, 'end')
    
    def limpar_campos_venda(self):
        self.entry_venda_produto_id.delete(0, 'end')
        self.entry_venda_quantidade.delete(0, 'end')
        self.entry_venda_cliente.delete(0, 'end')

def main():
    root = tk.Tk()
    app = InterfaceLoja(root)
    root.mainloop()

if __name__ == "__main__":
    main()