import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import os



# --- 1. CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(page_title="Smart Cities & Digital Divide Dashboard", layout="wide")


# --- 2. CARREGAMENTO INTEGRADO DE DADOS ---
@st.cache_data
def load_data():
    
    file_path = '../data/processed/dados_smart_cities_final.csv'
    
    if not os.path.exists(file_path):
        st.error(f"Erro: O ficheiro não foi encontrado em '{file_path}'. "
                 "Verifique se correu o notebook de processamento primeiro.")
        return pd.DataFrame()
    
    # Carregamento dos dados com o encoding correto para evitar erros de acentos
    df = pd.read_csv(file_path, encoding='utf-8-sig')


    # 1. Dicionário de mapeamento
    mapping = {
        'Year': ['Year', 'year', 'Ano'],
        'Cited_by': ['Cited by', 'citations', 'Citacoes', 'Citações', 'Citas'],
        'Author': ['Authors', 'Author full names', 'Autor'],
        'Topic': ['NMF_Topic_Name', 'Topico', 'Tópico', 'Topic_Label'],
        'Dimension': ['Dimension', 'Dynamic_Giffinger', 'Dimensao', 'Giffinger_Dimension'],
        'Index': ['Orientation_Index', 'Tech_Human_Index', 'Indice', 'Índice'],
        'Source': ['Source title', 'Source', 'Revista'],
        'Country': ['Country', 'País', 'Pais', 'paises', 'Country_Extracted']
    }

    for target, options in mapping.items():
        for opt in options:
            if opt in df.columns:
                df = df.rename(columns={opt: target})
                break

    # 2. LIMPEZA ROBUSTA DE PAÍSES
    def limpar_pais_func(aff):
        if pd.isna(aff) or aff == "":
            return "Unknown"
        primeiro_registo = str(aff).split(';')[0]
        partes = primeiro_registo.split(',')
        pais_bruto = partes[-1].strip().replace('.', '')
        
        norm_map = {
            "USA": "United States",
            "United States of America": "United States",
            "UK": "United Kingdom",
            "Great Britain": "United Kingdom",
            "Republic of India": "India",
            "People's Republic of China": "China"
        }
        return norm_map.get(pais_bruto, pais_bruto)

    if 'Affiliations' in df.columns:
        df['Country'] = df['Affiliations'].apply(limpar_pais_func)
    
   
    if 'Country' in df.columns:
        df = df[df['Country'] != "Unknown"]

    # 3. GARANTIR TIPOS NUMÉRICOS
    if 'Year' in df.columns:
        df['Year'] = pd.to_numeric(df['Year'], errors='coerce').fillna(0).astype(int)
    if 'Cited_by' in df.columns:
        df['Cited_by'] = pd.to_numeric(df['Cited_by'], errors='coerce').fillna(0)

    # 4. REMOVER COLUNAS DUPLICADAS
    df = df.loc[:, ~df.columns.duplicated()]
    
    return df

df = load_data()

if df.empty:
    st.stop()

# --- 3. SIDEBAR (FILTROS) ---
st.sidebar.title("Navegação")
page = st.sidebar.radio("Ir para:", ["Início", "Análise bibliométrica", "Análise de conteúdo", "Insights"])

anos = sorted([y for y in df['Year'].unique() if y > 0])
selected_years = st.sidebar.multiselect("Filtrar por Ano:", anos, default=anos)
df_filtered = df[df['Year'].isin(selected_years)]

if 'Country' in df_filtered.columns:
    lista_paises = sorted(df_filtered['Country'].dropna().unique())
    paises_selecionados = st.sidebar.multiselect("Procurar por País:", options=lista_paises)
    if paises_selecionados:
        df_filtered = df_filtered[df_filtered['Country'].isin(paises_selecionados)].copy()


# --- 4. PÁGINAS ---

if page == "Início":
    st.title("Smart Cities and Digital Divide")
    st.subheader("Observatório de Cidades Inteligentes")
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**O que são Smart Cities?**")
        st.write("""As cidades inteligentes são modelos de desenvolvimento urbano que utilizam tecnologias digitais para melhorar a qualidade de vida, 
        otimizar serviços públicos e promover a sustentabilidade ambiental. Através destas soluções, é possível gerir recursos 
        como energia e água, monitorizar a poluição e melhorar a mobilidade urbana.
        """)
    with col2:
        st.markdown("**O conceito de Digital Divide**")
        st.write("""
        Refere-se à lacuna entre indivíduos, famílias ou territórios no que diz respeito às oportunidades de acesso às Tecnologias 
        de Informação e Comunicação (TIC) e à capacidade de tirar partido das mesmas. Esta divisão manifesta-se 
        ao nível do acesso físico, das competências digitais e do uso efetivo das ferramentas.
        """)

    st.markdown("### Questão de Investigação")
    st.info('**"De que forma a literatura científica analisa a influência da exclusão digital nas smart cities e se essa análise prioriza os fatores sociais e de gestão face aos aspetos tecnológicos?"**')



elif page == "Análise bibliométrica":
    st.title("Análise Bibliométrica")
    tab1, tab2, tab3 = st.tabs(["Produção científica", "Localização", "Autores influentes"])
    
    with tab1:
        anual = df_filtered.groupby('Year').size().reset_index(name='Artigos')
        fig = px.line(anual, x='Year', y='Artigos', title="Produção Científica por Ano", markers=True)
        st.plotly_chart(fig, use_container_width=True)
       

    with tab2:

        st.subheader("Distribuição Geográfica Global")
        
        # 1. Verificar se a coluna mapeada 'Country' existe
        if 'Country' in df_filtered.columns:
            # Criar contagem baseada no nome mapeado
            paises_data = df_filtered['Country'].value_counts().reset_index()
            paises_data.columns = ['País', 'Artigos']
            
            # 2. Gerar o Mapa Coroplético
            fig_mapa = px.choropleth(
                paises_data, 
                locations="País", 
                locationmode='country names',
                color="Artigos", 
                hover_name="País",
                color_continuous_scale="Viridis",
                title="Volume de Publicações por País"
            )
            
            fig_mapa.update_layout(
                margin={"r":0,"t":50,"l":0,"b":0},
                geo=dict(showframe=False, projection_type='equirectangular')
            )
            st.plotly_chart(fig_mapa, use_container_width=True, key="mapa_geo_final")
            st.markdown("#### Top 10 Países em Produção Científica")
            st.dataframe(paises_data.head(10), use_container_width=True, hide_index=True)
            
            

        else:
            st.error("Erro técnico: A coluna de países não foi mapeada corretamente.")

            
    with tab3:
        st.subheader("Top 10 Autores por Impacto")
        if 'Author' in df_filtered.columns:
            autores_ranking = df_filtered.groupby('Author')['Cited_by'].sum().reset_index()
            autores_ranking = autores_ranking.sort_values('Cited_by', ascending=True).tail(10)
            
            fig_aut = px.bar(autores_ranking, x='Cited_by', y='Author', orientation='h',
                             color='Cited_by', color_continuous_scale='Viridis', text_auto='.0f')
            st.plotly_chart(fig_aut, use_container_width=True)
            
elif page == "Análise de conteúdo":
    st.title("Análise de Conteúdo e NLP") 
    tab1, tab2, tab3 = st.tabs(["Análise de tópicos", "Dimensões", "Social vs. Tecnológico"])
    
    with tab1:
        # Nuvem de palavras e tópicos
        st.subheader("Exploração Temática")
        if 'spacy_clean' in df_filtered.columns:
            text = " ".join(df_filtered['spacy_clean'].dropna().astype(str))
            wc = WordCloud(width=800, height=400, background_color='white').generate(text)
            fig, ax = plt.subplots(); ax.imshow(wc); ax.axis("off")
            st.pyplot(fig)
            
        # Média de citações por tópico 
        if 'NMF_Topic_Name' in df_filtered.columns:
            topic_cit = df_filtered.groupby('NMF_Topic_Name')['Cited by'].mean().reset_index().sort_values('Cited by')
            fig_t = px.bar(topic_cit, x='Cited by', y='NMF_Topic_Name', orientation='h', title="Média de Citações por Tópico")
            st.plotly_chart(fig_t, use_container_width=True)

            

    with tab2:
        if 'Dimension' in df_filtered.columns:
            counts = df_filtered['Dimension'].value_counts().reset_index()
            counts.columns = ['Dimensão', 'Artigos']
            st.plotly_chart(px.bar(counts, x='Dimensão', y='Artigos', color='Dimensão'), use_container_width=True)
            

    with tab3:
        if 'Index' in df_filtered.columns:
            fig = px.histogram(df_filtered, x='Index', nbins=30, title="Índice de Orientação S-BERT")
            fig.add_vline(x=0, line_dash="dash", line_color="red")
            st.plotly_chart(fig, use_container_width=True)
        
    


elif page == "Insights": 
    st.title("💡 Insights & Conclusões Estratégicas") 
    st.markdown("Resumo executivo das evidências encontradas no corpus científico.")

    st.divider()
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(label="Volume de Artigos", value=len(df), delta="Total Corpus")
    with col2:
        st.metric(label="País Líder", value="Índia", delta="8 Artigos")
    with col3:
        st.metric(label="Dimensão Dominante", value="Smart People", delta="Giffinger")
    with col4:
        st.metric(label="Média Citações (Caso)", value="25.3", delta="Maior Impacto")

    st.divider()

# --- 2. RESPOSTA À QUESTÃO DE INVESTIGAÇÃO ---
    st.subheader("Resposta à Questão de Investigação")
    st.success("""
**Como a literatura científica encara o impacto da digital divide nas Smart Cities?**

A literatura encara o hiato digital como o determinante central do sucesso urbano. A investigação demonstra que uma cidade só é 
verdadeiramente 'inteligente' quando a sua infraestrutura tecnológica é capaz de derrubar as barreiras da exclusão, 
garantindo que a inovação seja um motor de progresso social e não um vetor de novas desigualdades.
""")

# --- 3. PONTOS CHAVE ---
    c1, c2 = st.columns(2)
    with c1:
        with st.expander("Paradoxo Geográfico"):
            st.write("""
        Observou-se um paradoxo: embora a **Índia** lidere em volume, o conhecimento permanece concentrado no Norte Global. 
        Existe uma lacuna nas regiões teoricamente mais afetadas pela exclusão, sugerindo a necessidade de uma ciência 
        mais descentralizada.
        """)
        with st.expander("Dimensões"):
            st.write("""
        O domínio absoluto do pilar **'Smart People'** confirma a transição de uma visão puramente tecnológica (sensores/5G) 
        para uma abordagem centrada na literacia digital e no capital humano.
        """)

    with c2:
        with st.expander("Pragmatismo Científico"):
            st.write("""
        O tópico **'Projetos Urbanos e Estudos de Caso'** registou o maior impacto (25.3 citações), indicando que 
        a comunidade valoriza a prova de conceito e a implementação real acima de teorias abstratas.
        """)
        with st.expander("Recomendações Políticas"):
            st.info("""
        Investidores e decisores devem priorizar o investimento em competências digitais antes da infraestrutura física 
        para garantir que os serviços inteligentes sejam acessíveis a toda a população.
        """)

    st.divider()
    st.caption("Universidade de Aveiro | Introdução à Ciência de Dados | 2025")