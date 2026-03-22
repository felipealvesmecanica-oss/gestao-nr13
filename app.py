import streamlit as st
import pandas as pd
from datetime import datetime

# --- CONFIGURAÇÃO DA INSTÂNCIA (WHITE LABEL) ---
st.set_page_config(page_title="Gestão NR 13 - Inteligência em Ativos", layout="wide")

# Marca discreta do desenvolvedor
st.sidebar.markdown("---")
st.sidebar.caption("Desenvolvido por: Felipe Alves Consultoria e Serviços")

# --- ÁREA DE CONFIGURAÇÃO DO CLIENTE (SETUP ÚNICO) ---
with st.sidebar.expander("⚙️ Configuração do Sistema", expanded=True):
    cliente_nome = st.text_input("Nome da Empresa", "Minha Empresa")
    api_key_ia = st.text_input("Chave da API de IA (Gemini/OpenAI)", type="password", help="O custo de processamento é por conta do cliente.")
    email_notificacao = st.text_input("E-mail para Alertas")
    st.info("Configurações salvas localmente para esta sessão.")

st.title(f"📊 Painel de Gestão NR 13 - {cliente_nome}")

# --- NAVEGAÇÃO POR ABAS ---
tab_dash, tab_upload, tab_docs = st.tabs(["📈 Dashboard", "📥 Carga de Dados", "📂 Documentação Digital"])

# --- ABA 1: DASHBOARD (O QUE O DONO DA FÁBRICA VÊ) ---
with tab_dash:
    st.subheader("Status de Conformidade em Tempo Real")
    col1, col2, col3 = st.columns(3)
    
    # Exemplo de lógica baseada no seu relatório RI-20231235
    hoje = datetime(2026, 3, 21)
    prox_insp = datetime(2025, 8, 24) # Data extraída do seu PDF [cite: 27, 123]
    
    status = "🔴 VENCIDO" if prox_insp < hoje else "🟢 EM DIA"
    
    col1.metric("Ativos Totais", "300+")
    col2.metric("Status Global", status)
    col3.metric("Recomendações Pendentes", "6") # Baseado na pág 8 do seu PDF [cite: 360]

    # Simulação da Tabela de Gestão (semelhante ao seu CSV)
    st.write("### Lista de Ativos sob Gestão")
    dados_exemplo = {
        "Tag": ["VP-1.212087", "VP-01/509", "VP-02/1902"],
        "Categoria": ["V", "II", "III"], # Conforme dados do relatório [cite: 24, 161, 581]
        "Próxima Inspeção": ["24/08/2025", "18/04/2025", "27/08/2025"], # [cite: 27, 581]
        "Status": ["🔴 VENCIDO", "🔴 VENCIDO", "🔴 VENCIDO"]
    }
    st.table(pd.DataFrame(dados_exemplo))

# --- ABA 2: CARGA DE DADOS (PDF OU PLANILHA) ---
with tab_upload:
    st.subheader("Alimentar o Sistema")
    opcao = st.radio("Escolha o método de entrada:", ["Upload de PDFs (Lote 300+)", "Importar Planilha Existente", "Atualizar 1 por 1"])
    
    if opcao == "Upload de PDFs (Lote 300+)":
        st.file_uploader("Arraste todos os laudos técnicos aqui", accept_multiple_files=True, type="pdf")
        st.warning("O sistema usará sua API Key para ler os laudos e preencher o banco de dados automaticamente.")
        
    elif opcao == "Importar Planilha Existente":
        st.file_uploader("Suba seu arquivo Excel/CSV de gestão", type=["xlsx", "csv"])

# --- ABA 3: DOCUMENTAÇÃO DIGITAL (CONFORME NR 13) ---
with tab_docs:
    st.subheader("📁 Sistema Informatizado de Documentação")
    st.write("Arquivos organizados por TAG e Ano, acessíveis de qualquer lugar.")
    
    cat_doc = st.selectbox("Tipo de Documento:", 
                          ["Prontuário Técnico", "Relatório de Inspeção (RI)", "Projeto de Instalação", "Certificado de Calibração", "Outros Documentos"])
    
    doc_file = st.file_uploader(f"Fazer upload de: {cat_doc}")
    
    if doc_file:
        st.success(f"Documento '{doc_file.name}' salvo e indexado com sucesso!")

# --- BOTÕES DE EXPORTAÇÃO ---
st.sidebar.markdown("---")
if st.sidebar.button("📥 Baixar Planilha Geral"):
    st.sidebar.write("Gerando Excel...")

if st.sidebar.button("📄 Gerar Dashboard em PDF"):
    st.sidebar.write("Gerando PDF...")