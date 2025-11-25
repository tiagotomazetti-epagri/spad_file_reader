# 📊 Processador de Dados com Streamlit

Um aplicativo web interativo desenvolvido com **Streamlit** para processar, analisar e visualizar dados de séries temporais. Converte timestamps em sequências numéricas, calcula estatísticas descritivas e gera visualizações de densidade de probabilidade.

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.0%2B-FF4B4B)](https://streamlit.io/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

---

## 🎯 Funcionalidades

- **Upload de Arquivos**: Carregue arquivos `.txt` contendo dados de datetime e valores numéricos
- **Processamento Automático**: Converte timestamps em inteiros sequenciais (1, 2, 3, ...)
- **Análise Estatística**: Calcula média, desvio padrão, valores mínimo e máximo
- **Visualização KDE**: Gráfico interativo com histograma, curva de densidade (Kernel Density Estimator) e indicadores estatísticos
- **Exportação de Dados**: Baixe os dados processados em formato `.csv` ou `.xlsx`
- **Interface Intuitiva**: Design limpo e responsivo com Streamlit

---

## 📋 Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- Conexão com a internet (para primeira instalação)

---

## 🚀 Instalação

### 1. Clone o Repositório

```bash
git clone git@github.com:tiagotomazetti-epagri/spad_file_reader.git
cd streamlit-data-processor
```

### 2. Crie um Ambiente Virtual

```bash
# Linux/macOS
python3 -m venv streamlit_env
source streamlit_env/bin/activate

# Windows
python -m venv streamlit_env
streamlit_env\Scripts\activate
```

### 3. Instale as Dependências

```bash
pip install -r requirements.txt
```

Ou instale manualmente:

```bash
pip install streamlit pandas numpy matplotlib scipy openpyxl
```

---

## 💻 Como Usar

### Executar o Aplicativo

```bash
streamlit run streamlit_app.py
```

O aplicativo abrirá automaticamente em `http://localhost:8501`

### Passo a Passo

1. **Carregue um arquivo `.txt`** usando a barra lateral esquerda
2. **Visualize os dados** na tabela de dados carregados
3. **Analise as estatísticas** (média, desvio padrão, min/max)
4. **Explore o gráfico KDE** com histograma e curva de densidade
5. **Baixe os resultados** em CSV ou XLSX

---

## 📁 Formato do Arquivo de Entrada

O arquivo `.txt` deve conter **exatamente 2 colunas** separadas por espaço ou tabulação:

### Exemplo

```
2024-01-01 10:00:00 23.5
2024-01-01 10:15:00 24.2
2024-01-01 10:30:00 23.8
2024-01-01 10:45:00 25.1
2024-01-01 11:00:00 24.9
2024-01-01 11:15:00 26.3
```

### Especificações

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| 1 | datetime | Data e hora (qualquer formato válido) |
| 2 | float | Valor numérico |

### Requisitos

- Mínimo 2 linhas de dados
- Separador: espaço ou tabulação
- Sem cabeçalho
- Valores numéricos válidos na segunda coluna

---

## 📊 Formato de Saída

Após o processamento, o arquivo exportado conterá:

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| sequence | int | Inteiro sequencial (1, 2, 3, ...) |
| value | float | Valor original da segunda coluna |

### Exemplo de Saída

```
sequence,value
1,23.5
2,24.2
3,23.8
4,25.1
5,24.9
6,26.3
```

---

## 📈 Visualizações

### Gráfico KDE

O gráfico interativo inclui:

- **Histograma** (barras azuis): Distribuição de frequência dos dados
- **Curva KDE** (linha azul escura): Estimativa suave da densidade de probabilidade
- **Linha de Média** (linha vermelha tracejada): Valor médio dos dados
- **Linhas de Desvio Padrão** (linhas laranja pontilhadas): Intervalo de ±1σ

### Estatísticas Exibidas

- **Média (μ)**: Valor médio dos dados
- **Desvio Padrão (σ)**: Medida de dispersão dos dados
- **Mínimo/Máximo**: Valores extremos do conjunto

---

## 🗂️ Estrutura do Projeto

```
streamlit-data-processor/
├── streamlit_app.py          # Script principal da aplicação
├── requirements.txt          # Dependências do projeto
├── sample_data.txt           # Arquivo de exemplo para testes
├── README.md                 # Este arquivo
├── LICENSE                   # Licença do projeto
└── .gitignore               # Arquivos ignorados pelo Git
```

---

## 📦 Dependências

| Pacote | Versão | Descrição |
|--------|--------|-----------|
| streamlit | ≥1.0 | Framework web para aplicações Python |
| pandas | ≥1.3 | Manipulação e análise de dados |
| numpy | ≥1.20 | Computação numérica |
| matplotlib | ≥3.4 | Visualização de gráficos |
| scipy | ≥1.7 | Ferramentas científicas (KDE) |
| openpyxl | ≥3.6 | Leitura/escrita de arquivos Excel |

---

## 🧪 Testando com Dados de Exemplo

Um arquivo de exemplo (`sample_data.txt`) está incluído no repositório. Para testar:

1. Execute o aplicativo: `streamlit run streamlit_app.py`
2. Na barra lateral, clique em "Browse files"
3. Selecione `sample_data.txt`
4. Visualize os resultados e baixe os dados processados

---

## ⚙️ Configuração Avançada

### Personalizar Porta

```bash
streamlit run streamlit_app.py --server.port=8000
```

### Modo Headless (sem interface gráfica)

```bash
streamlit run streamlit_app.py --server.headless=true
```

### Limpar Cache

```bash
streamlit cache clear
```

---

## 🐛 Solução de Problemas

### Erro: "ModuleNotFoundError: No module named 'streamlit'"

**Solução**: Certifique-se de que o ambiente virtual está ativado e instale as dependências:

```bash
pip install -r requirements.txt
```

### Erro: "No module named 'matplotlib'"

**Solução**: Instale matplotlib:

```bash
pip install matplotlib
```

### Arquivo não é reconhecido

**Verificações**:
- O arquivo tem exatamente 2 colunas?
- As colunas estão separadas por espaço ou tabulação?
- Os valores numéricos na segunda coluna são válidos?
- O arquivo tem extensão `.txt`?

### Gráfico não aparece

**Solução**: Aguarde alguns segundos para o matplotlib construir o cache de fontes na primeira execução.

---

## 📝 Exemplos de Uso

### Exemplo 1: Dados de Temperatura

```bash
# Arquivo: temperatura.txt
2024-01-01 06:00:00 18.5
2024-01-01 12:00:00 25.3
2024-01-01 18:00:00 22.1
2024-01-02 06:00:00 17.8
```

Resultado: Análise da distribuição de temperatura ao longo do tempo.

### Exemplo 2: Dados de Sensor IoT

```bash
# Arquivo: sensor_umidade.txt
2024-11-25 10:00:00 65.2
2024-11-25 10:15:00 64.8
2024-11-25 10:30:00 66.1
2024-11-25 10:45:00 65.5
```

Resultado: Visualização da variabilidade de umidade com estatísticas descritivas.

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

---

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

---

## 👨‍💻 Autor

Desenvolvido como uma ferramenta para processamento e análise de dados de séries temporais.

---

## 📞 Suporte

Para dúvidas, sugestões ou relatos de bugs, abra uma [issue](https://github.com/seu-usuario/streamlit-data-processor/issues) no repositório.

---

## 🔗 Links Úteis

- [Documentação do Streamlit](https://docs.streamlit.io/)
- [Documentação do Pandas](https://pandas.pydata.org/docs/)
- [Documentação do Matplotlib](https://matplotlib.org/stable/contents.html)
- [SciPy - Kernel Density Estimation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.gaussian_kde.html)

---

## 🎓 Conceitos Utilizados

### Kernel Density Estimator (KDE)

O KDE é um método não-paramétrico para estimar a função de densidade de probabilidade de uma variável aleatória. Diferentemente de um histograma, o KDE produz uma curva suave que melhor representa a distribuição dos dados.

### Desvio Padrão (σ)

Medida de dispersão que indica o quanto os dados se desviam da média. Um desvio padrão menor indica que os dados estão mais próximos da média.

---

**Última atualização**: Novembro de 2025

---

## ⭐ Se Este Projeto Foi Útil

Se você achou este projeto útil, considere dar uma estrela ⭐ no repositório!
