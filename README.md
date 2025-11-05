# loja-art

# 🎨 Sistema de Gestão para Loja de Artesanato
Um sistema completo para gerenciamento de lojas de artesanato, desenvolvido em Python com interface gráfica intuitiva e banco de dados SQLite.

## ✨ Funcionalidades
## 📦 Gestão de Estoque
Cadastro de produtos com categorias

Controle de quantidades em estoque

Preços de compra e venda

Gestão de fornecedores

Alertas de estoque baixo

## 💰 Operações Comerciais
Registro de compras (entradas no estoque)

Registro de vendas (saídas do estoque)

Cálculo automático de lucro

Histórico completo de transações

## 📊 Relatórios e Análises
Relatório de Vendas: Por período, com receita e lucro

Relatório de Estoque: Valor total, margens de lucro

Produtos Mais Vendidos: Ranking com filtros de período

Dashboard Interativo: Gráficos e estatísticas visuais

## 📈 Gráficos e Visualizações
Vendas por categoria

Produtos com estoque baixo

Top produtos mais vendidos

Receita por produto

## 💾 Exportação de Dados
CSV e Excel

Gráficos em PNG/JPG

Relatórios completos

Backup de todos os dados

## 🚀 Como Usar
Pré-requisitos
Python 3.7+

Pip (gerenciador de pacotes Python)

Instalação
Clone ou baixe os arquivos do projeto

Instale as dependências:

bash
```
pip install pandas matplotlib seaborn openpyxl
```
Execute o sistema:

bash
```
python interface_loja.py
```
População do Banco de Dados (Opcional)
Para testar com dados de exemplo realistas:

bash
```
python popular_banco_dados.py
```
Este comando adiciona 30 produtos de artesanato e simula 500 vendas.

🏗️ Estrutura do Projeto
text
```
sistema_artesanato/
├── interface_loja.py          # Interface gráfica principal
├── sistema_loja.py            # Lógica do sistema e banco de dados
├── popular_banco_dados.py     # Script para popular com dados de exemplo
├── dados_exemplo.py           # Dados iniciais básicos
├── loja_artesanato.db         # Banco de dados SQLite (criado automaticamente)
└── README.md                  # Este arquivo
```
## 📋 Módulos do Sistema
1. Aba Produtos
Cadastrar novos produtos

Visualizar lista completa

Editar informações

Consultar estoque atual

2. Aba Compras
Registrar entrada de mercadoria

Atualização automática do estoque

Histórico de compras por fornecedor

3. Aba Vendas
Processar vendas com verificação de estoque

Histórico de vendas com detalhes do cliente

Cálculo automático de totais

4. Aba Mais Vendidos ⭐
Ranking dos produtos mais vendidos

Filtros por período personalizado

Gráficos comparativos

Exportação de relatórios

5. Aba Dashboard
Visão geral do negócio

Gráficos de desempenho

Métricas importantes

## 🗃️ Estrutura do Banco de Dados
Tabela produtos
ID, Nome, Descrição, Categoria

Preço de Compra, Preço de Venda

Quantidade em Estoque, Fornecedor

Data de Cadastro

Tabela compras
ID, Produto_ID, Quantidade

Preço Unitário, Data da Compra

Fornecedor

Tabela vendas
ID, Produto_ID, Quantidade

Preço Unitário, Data da Venda

Cliente

## 💡 Exemplos de Uso
Cadastrando um Novo Produto
Acesse a aba "Produtos"

Preencha: Nome, Categoria, Preços, Quantidade

Clique em "Adicionar Produto"

Realizando uma Venda
Vá para a aba "Vendas"

Informe o ID do produto e quantidade

Sistema verifica estoque automaticamente

Confirme a venda

Gerando Relatório de Mais Vendidos
Acesse "Mais Vendidos"

Defina o período em dias

Escolha quantos produtos mostrar

Clique em "Gerar Relatório"

Exporte para CSV se necessário

## 🎯 Categorias de Produtos Incluídas
Cerâmica: Vasos, conjuntos, peças decorativas

Bijuteria: Colares, brincos, pulseiras

Decoração: Quadros, velas, cestarias

Utilidades: Potes, tábuas, jogos americanos

Brinquedos: Bonecas, carrinhos, quebra-cabeças

Papelaria: Cadernos, canetas, marcadores

Natal: Enfeites, guirlandas, estrelas

## 🔧 Personalização
Adicionar Novas Categorias
Edite o array produtos_artesanato no arquivo popular_banco_dados.py

Modificar Margens de Lucro
Ajuste a relação entre preco_compra e preco_venda nos scripts

Expandir Relatórios
Adicione novas queries SQL no arquivo sistema_loja.py

## 📊 Métricas e Indicadores
Lucro por Produto: preco_venda - preco_compra

Margem de Lucro: (lucro / preco_venda) * 100

Giro de Estoque: vendas / estoque_medio

Ticket Médio: receita_total / numero_vendas

## 🛠️ Tecnologias Utilizadas
Python 3: Linguagem principal

Tkinter: Interface gráfica

SQLite: Banco de dados

Pandas: Análise de dados

Matplotlib: Gráficos e visualizações

Seaborn: Estilização de gráficos

## 🤝 Contribuindo
Faça um fork do projeto

Crie uma branch para sua feature (git checkout -b feature/AmazingFeature)

Commit suas mudanças (git commit -m 'Add some AmazingFeature')

Push para a branch (git push origin feature/AmazingFeature)

Abra um Pull Request

## 📝 Licença
Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

## 🆘 Suporte
Em caso de problemas:

Verifique se todas as dependências estão instaladas

Confirme que o Python 3.7+ está instalado

Execute o script de população de dados para testar

Verifique as permissões de escrita na pasta do projeto

## 🎉 Próximas Funcionalidades
Controle de clientes

Vendas com múltiplos produtos

Relatórios financeiros avançados

Backup automático

Sistema de usuários e permissões

Integração com impressora fiscal

Desenvolvido com ❤️ para artesãos e pequenos empreendedores

Sistema em constante evolução - Suas sugestões são bem-vindas!