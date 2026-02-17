import streamlit as st
import pandas as pd

# Configuração da página
st.set_page_config(page_title="Conversor Shopee -> Circuit", page_icon="🚚")

st.title("🚚 Otimizador de Rota: Shopee para Circuit")
st.markdown("""
1. Baixe o arquivo da Shopee.
2. Suba o arquivo abaixo.
3. Baixe o novo arquivo e importe no **Circuit for Teams**.
""")

# Upload do arquivo
uploaded_file = st.file_uploader("Escolha a planilha da Shopee (CSV)", type="csv")

if uploaded_file is not None:
    try:
        # Lendo o arquivo original
        df = pd.read_csv(uploaded_file)
        
        # Criando a estrutura para o Circuit
        # O Circuit aceita Latitude/Longitude ou Endereço Completo
        # Vamos enviar os dois para garantir precisão máxima
        
        df_circuit = pd.DataFrame()
        
        # 1. Identificação (Nome do cliente ou número do pacote)
        df_circuit['Name'] = df['SPX TN']
        
        # 2. Endereço Completo
        df_circuit['Address'] = df['Destination Address'] + ", " + df['Bairro'] + ", " + df['City']
        
        # 3. Coordenadas (Isso evita erros de GPS)
        df_circuit['Latitude'] = df['Latitude']
        df_circuit['Longitude'] = df['Longitude']
        
        # 4. Notas (O que você precisa ver quando chegar no local)
        # Exemplo: "Pedido: BR123 | Bairro: Centro"
        df_circuit['Notes'] = "Pacote: " + df['SPX TN'] + " | Bairro: " + df['Bairro']
        
        st.success("✅ Arquivo processado com sucesso!")
        
        # Visualização dos dados convertidos
        st.write("Prévia do que será enviado ao Circuit:")
        st.dataframe(df_circuit.head())

        # Botão para baixar o novo CSV
        csv = df_circuit.to_csv(index=False).encode('utf-8-sig')
        
        st.download_button(
            label="📥 Baixar Planilha para o Circuit",
            data=csv,
            file_name="rota_circuit_pronta.csv",
            mime="text/csv",
        )
        
    except Exception as e:
        st.error(f"Erro ao processar arquivo: {e}")
        st.info("Verifique se o arquivo é o mesmo que você baixa no app da Shopee.")

st.divider()
st.caption("Criado para automação de rotas logísticas.")
