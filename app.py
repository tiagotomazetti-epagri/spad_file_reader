import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from io import BytesIO
import warnings

warnings.filterwarnings("ignore")

# Configuração da página
st.set_page_config(
    page_title="Processador de Dados",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📊 Processador de Dados com Streamlit")
st.markdown("""
Este aplicativo permite que você:
- Carregue um arquivo `.txt` com dados de datetime e valores float
- Converta a coluna de datetime em inteiros sequenciais
- Visualize estatísticas (média, desvio padrão) e um gráfico KDE
- Baixe o resultado em formato `.csv` ou `.xlsx`
""")

st.divider()

# Sidebar para upload
with st.sidebar:
    st.header("⚙️ Configurações")
    uploaded_file = st.file_uploader(
        "Carregue um arquivo .txt",
        type=["txt"],
        help="Arquivo deve ter duas colunas: datetime e float"
    )
    
    if uploaded_file is not None:
        st.success("✅ Arquivo carregado com sucesso!")

# Processamento dos dados
if uploaded_file is not None:
    try:
        # Ler o arquivo
        df = pd.read_csv(uploaded_file, sep=r'\s+', header=None, names=['date', 'time', 'value'])
        
        # Validar se temos exatamente 3 colunas
        if len(df.columns) != 3:
            st.error(f"❌ Erro: O arquivo deve ter exatamente 3 colunas. Encontradas: {len(df.columns)}")
            st.stop()
        
        # Validar se a terceira coluna é numérica
        try:
            df['value'] = pd.to_numeric(df['value'])
        except ValueError:
            st.error("❌ Erro: A terceira coluna não contém valores numéricos válidos.")
            st.stop()
        
        # Converter datetime para inteiros sequenciais
        df['sequence'] = range(1, len(df) + 1)
        
        # Remover a coluna original de datetime
        df_processed = df[['sequence', 'value']].copy()
        
        # Calcular estatísticas
        mean_value = df['value'].mean()
        std_value = df['value'].std()
        
        # Exibir dados originais
        st.subheader("📋 Dados Carregados")
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total de Registros", len(df))
        
        with col2:
            st.metric("Colunas Detectadas", len(df.columns))
        
        st.dataframe(df.head(10), use_container_width=True)
        
        st.divider()
        
        # Exibir estatísticas
        st.subheader("📈 Estatísticas dos Valores")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Média", f"{mean_value:.4f}")
        
        with col2:
            st.metric("Desvio Padrão", f"{std_value:.4f}")
        
        with col3:
            st.metric("Mínimo / Máximo", f"{df['value'].min():.4f} / {df['value'].max():.4f}")
        
        st.divider()
        
        # Gráfico KDE
        st.subheader("📊 Gráfico KDE (Kernel Density Estimator)")
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Plotar histograma com KDE
        ax.hist(df['value'], bins=30, density=True, alpha=0.6, color='skyblue', edgecolor='black', label='Histograma')
        
        # Adicionar KDE
        df['value'].plot(kind='kde', ax=ax, linewidth=2, color='darkblue', label='KDE')
        
        # Adicionar linha de média
        ax.axvline(mean_value, color='red', linestyle='--', linewidth=2, label=f'Média: {mean_value:.4f}')
        
        # Adicionar linhas de desvio padrão
        ax.axvline(mean_value - std_value, color='orange', linestyle=':', linewidth=1.5, label=f'±1 Desvio Padrão')
        ax.axvline(mean_value + std_value, color='orange', linestyle=':', linewidth=1.5)
        
        ax.set_xlabel('Valores', fontsize=12)
        ax.set_ylabel('Densidade', fontsize=12)
        ax.set_title('Distribuição de Valores com KDE', fontsize=14, fontweight='bold')
        ax.legend(loc='upper right')
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        st.pyplot(fig)
        
        st.divider()
        
        # Dados processados
        st.subheader("✅ Dados Processados")
        st.dataframe(df_processed.head(10), use_container_width=True)
        
        st.divider()
        
        # Download dos dados
        st.subheader("💾 Baixar Dados Processados")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Download em CSV
            csv_data = df_processed.to_csv(index=False)
            st.download_button(
                label="📥 Baixar como CSV",
                data=csv_data,
                file_name="dados_processados.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with col2:
            # Download em XLSX
            buffer = BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                df_processed.to_excel(writer, index=False, sheet_name='Dados')
            buffer.seek(0)
            
            st.download_button(
                label="📥 Baixar como XLSX",
                data=buffer,
                file_name="dados_processados.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )
        
        st.success("✅ Processamento concluído com sucesso!")
    
    except Exception as e:
        st.error(f"❌ Erro ao processar o arquivo: {str(e)}")
        st.info("💡 Dica: Certifique-se de que o arquivo tem exatamente 2 colunas (datetime e float) separadas por espaço ou tabulação.")

else:
    st.info("👈 Carregue um arquivo `.txt` usando a barra lateral para começar.")
