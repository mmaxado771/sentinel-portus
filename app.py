import streamlit as st
import pandas as pd
import PyPDF2
import re

# Configuração da Identidade
st.set_page_config(page_title="Sentinel - Portus", page_icon="🛡️", layout="wide")

# Cabeçalho "Uma solução Portus"
st.markdown("""
    <div style="text-align: center; padding-bottom: 20px;">
        <h1 style="color: #1E293B; margin-bottom: 0;">🛡️ SENTINEL</h1>
        <p style="font-size: 1.2rem; color: #64748B; font-weight: 400; margin-top: 0;">
            Gestão e Inteligência de Convivência
        </p>
        <span style="background-color: #F1F5F9; padding: 5px 15px; border-radius: 20px; font-size: 0.8rem; color: #475569; border: 1px solid #E2E8F0;">
            Uma solução <b>PORTUS</b>
        </span>
    </div>
""", unsafe_allow_html=True)

# Motor de Extração
def extrair_dados_sentinel(pdf_file):
    estudantes = []
    leitor = PyPDF2.PdfReader(pdf_file)
    texto_completo = "\n".join([pagina.extract_text() for pagina in leitor.pages])
    blocos = re.split(r'Aluno\s*:', texto_completo)
    for bloco in blocos[1:]:
        dados = re.search(r'\d+\s*-\s*(\d+)\s+(.*?)\s+Data Nas:\s*(\d{2}/\d{2}/\d{4})', bloco)
        if dados:
            end = re.search(r'Endereço\s*:\s*(.*?)\s+Bairro', bloco)
            bairro = re.search(r'Bairro\s*:\s*(.*?)\s+CEP', bloco)
            estudantes.append({
                "matricula": dados.group(1),
                "nome": dados.group(2).strip().upper(),
                "data_nascimento": dados.group(3),
                "endereco": end.group(1).strip().upper() if end else "",
                "bairro": bairro.group(1).strip().upper() if bairro else ""
            })
    return pd.DataFrame(estudantes).drop_duplicates(subset=['nome'])

# Interface
st.subheader("📥 Processamento de Relatórios")
arquivo = st.file_uploader("Arraste o PDF de cadastro aqui", type="pdf")

if arquivo:
    df = extrair_dados_sentinel(arquivo)
    st.success(f"O Sentinel identificou {len(df)} alunos.")
    st.dataframe(df, use_container_width=True)
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Baixar CSV para Excel", csv, "alunos_sentinel.csv", "text/csv")

st.markdown("---")
st.markdown("<div style='text-align: center; color: #94A3B8; font-size: 0.8rem;'>Uma solução Portus • 2026</div>", unsafe_allow_html=True)