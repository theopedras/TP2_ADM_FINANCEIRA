import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


# ============================================================================
# APLICAÇÃO: COMPARADOR DE SISTEMAS DE AMORTIZAÇÃO (SAC x PRICE)
# ============================================================================
# Este arquivo implementa uma aplicação web interativa utilizando Streamlit
# para comparar dois sistemas clássicos de amortização de dívidas:
#   - SAC  : Sistema de Amortização Constante
#   - PRICE: Sistema Francês de Amortização (parcelas fixas)
#
# O foco dos comentários será SEMPRE a lógica financeira, e não a sintaxe
# de Python ou da biblioteca Streamlit. A ideia é que o estudante consiga
# entender "o que está acontecendo financeiramente" em cada etapa do cálculo.
# ============================================================================


# ----------------------------------------------------------------------------
# Função de cálculo da Tabela SAC (Sistema de Amortização Constante)
# ----------------------------------------------------------------------------
def calcular_tabela_sac(valor_financiamento: float, taxa_juros_mensal: float, prazo_meses: int) -> pd.DataFrame:
    """
    Calcula a tabela de amortização pelo sistema SAC.

    Parâmetros
    ----------
    valor_financiamento : float
        Valor principal do financiamento (capital tomado emprestado).
    taxa_juros_mensal : float
        Taxa de juros mensal em decimal (ex.: 0.02 para 2% ao mês).
    prazo_meses : int
        Número total de períodos (meses) do financiamento.

    Retorno
    -------
    DataFrame com as colunas:
        - Mes
        - Prestacao
        - Juros
        - Amortizacao
        - Saldo_Devedor
    """

    # No SAC, a característica principal é que a AMORTIZAÇÃO é CONSTANTE.
    # Ou seja, a cada mês devolvemos ao banco exatamente o mesmo valor de
    # principal (capital), independente da taxa de juros.
    # Fórmula da amortização constante:
    #   Amortização = Valor do Financiamento / Prazo em Meses
    amortizacao_constante = valor_financiamento / prazo_meses

    # O saldo devedor inicial é o valor total do financiamento,
    # pois ainda não fizemos nenhum pagamento.
    saldo_devedor = valor_financiamento

    # Listas para armazenar a evolução mês a mês.
    meses = []
    prestacoes = []
    juros = []
    amortizacoes = []
    saldos = []

    # Vamos iterar mês a mês, calculando juros, prestação e saldo devedor.
    for mes in range(1, prazo_meses + 1):
        # JUROS DO PERÍODO:
        # No regime de juros simples sobre saldo devedor, o juro de cada mês
        # é calculado sobre o saldo devedor do mês ANTERIOR.
        # Fórmula:
        #   Juros_mês = Saldo_Devedor_Anterior * Taxa_Juros_Mensal
        juros_mes = saldo_devedor * taxa_juros_mensal

        # PRESTAÇÃO DO MÊS:
        # No SAC, a prestação é composta por:
        #   Prestação = Juros do Mês + Amortização Constante
        # Por isso, como a amortização é fixa e os juros caem ao longo do tempo,
        # a prestação é DECRESCENTE.
        prestacao_mes = juros_mes + amortizacao_constante

        # NOVO SALDO DEVEDOR:
        # O saldo devedor reduz exatamente pelo valor amortizado.
        # Fórmula:
        #   Saldo_Devedor_Novo = Saldo_Devedor_Anterior - Amortização
        saldo_devedor = saldo_devedor - amortizacao_constante

        # Armazenamos os resultados deste mês nas listas.
        meses.append(mes)
        prestacoes.append(prestacao_mes)
        juros.append(juros_mes)
        amortizacoes.append(amortizacao_constante)
        # Importante: o saldo devedor aqui já é o saldo APÓS o pagamento do mês.
        saldos.append(max(saldo_devedor, 0.0))  # Usa-se max para evitar pequenos erros numéricos negativos.

    # Criamos um DataFrame consolidando todas as informações da tabela SAC.
    tabela_sac = pd.DataFrame({
        "Mês": meses,
        "Prestação": prestacoes,
        "Juros": juros,
        "Amortização": amortizacoes,
        "Saldo Devedor": saldos,
    })

    return tabela_sac


# ----------------------------------------------------------------------------
# Função de cálculo da Tabela PRICE (Sistema Francês - Parcelas Fixas)
# ----------------------------------------------------------------------------
def calcular_tabela_price(valor_financiamento: float, taxa_juros_mensal: float, prazo_meses: int) -> pd.DataFrame:
    """
    Calcula a tabela de amortização pelo sistema PRICE (Sistema Francês).

    Parâmetros
    ----------
    valor_financiamento : float
        Valor principal do financiamento (capital tomado emprestado).
    taxa_juros_mensal : float
        Taxa de juros mensal em decimal (ex.: 0.02 para 2% ao mês).
    prazo_meses : int
        Número total de períodos (meses) do financiamento.

    Retorno
    -------
    DataFrame com as colunas:
        - Mes
        - Prestacao
        - Juros
        - Amortizacao
        - Saldo_Devedor
    """

    # A principal característica do sistema PRICE é que a PRESTAÇÃO é FIXA
    # ao longo de todo o prazo. Isso significa que a soma "Juros + Amortização"
    # será constante a cada mês, embora a PROPORÇÃO entre juros e amortização
    # mude ao longo do tempo.
    #
    # A fórmula da prestação (conhecida como fórmula da Anuidade Uniforme ou PMT)
    # é dada por:
    #
    #   PMT = PV * [ i * (1 + i)^n ] / [ (1 + i)^n - 1 ]
    #
    # onde:
    #   PMT = valor da prestação fixa
    #   PV  = valor presente (valor do financiamento)
    #   i   = taxa de juros por período (mensal)
    #   n   = número total de períodos (meses)

    # Se a taxa de juros for zero, evitamos divisão por zero e
    # tratamos como prestações de amortização pura (sem juros).
    if taxa_juros_mensal == 0:
        prestacao_fixa = valor_financiamento / prazo_meses
    else:
        i = taxa_juros_mensal
        n = prazo_meses
        prestacao_fixa = valor_financiamento * (i * (1 + i) ** n) / ((1 + i) ** n - 1)

    # O saldo devedor inicial é igual ao valor do financiamento.
    saldo_devedor = valor_financiamento

    # Listas para armazenar a evolução mês a mês.
    meses = []
    prestacoes = []
    juros = []
    amortizacoes = []
    saldos = []

    for mes in range(1, prazo_meses + 1):
        # JUROS DO PERÍODO:
        # Assim como no SAC, os juros de cada mês incidem sobre o saldo
        # devedor do mês ANTERIOR.
        #   Juros_mês = Saldo_Devedor_Anterior * Taxa_Juros_Mensal
        juros_mes = saldo_devedor * taxa_juros_mensal

        # AMORTIZAÇÃO DO MÊS:
        # Como a prestação é fixa, a amortização passa a ser a "sobra"
        # da prestação após o pagamento dos juros.
        # Fórmula:
        #   Amortização_mês = Prestação_Fixa - Juros_mês
        # Observe que:
        #   - No começo do financiamento, os juros são altos, portanto a
        #     amortização é baixa.
        #   - Com o passar do tempo, os juros caem (porque o saldo devedor cai)
        #     e, consequentemente, a amortização cresce.
        amortizacao_mes = prestacao_fixa - juros_mes

        # NOVO SALDO DEVEDOR:
        # Reduzimos o saldo devedor exatamente pelo valor amortizado.
        saldo_devedor = saldo_devedor - amortizacao_mes

        meses.append(mes)
        prestacoes.append(prestacao_fixa)
        juros.append(juros_mes)
        amortizacoes.append(amortizacao_mes)
        saldos.append(max(saldo_devedor, 0.0))

    tabela_price = pd.DataFrame({
        "Mês": meses,
        "Prestação": prestacoes,
        "Juros": juros,
        "Amortização": amortizacoes,
        "Saldo Devedor": saldos,
    })

    return tabela_price


# ----------------------------------------------------------------------------
# Função auxiliar: resumo de totais de juros e pagamentos
# ----------------------------------------------------------------------------
def calcular_resumo_financeiro(tabela: pd.DataFrame) -> dict:
    """
    A partir de uma tabela de amortização (SAC ou PRICE),
    calcula os principais indicadores financeiros.

    Retorna um dicionário com:
        - primeira_prestacao
        - ultima_prestacao
        - total_pago
        - total_juros
    """

    # TOTAL PAGO:
    # É a soma de todas as prestações pagas ao longo do prazo.
    total_pago = tabela["Prestação"].sum()

    # TOTAL DE JUROS:
    # É a soma de todos os juros pagos ao longo do financiamento.
    total_juros = tabela["Juros"].sum()

    # PRIMEIRA E ÚLTIMA PRESTAÇÃO:
    # Em SAC: primeira prestação é a maior, e a última é a menor.
    # Em PRICE: as prestações são todas iguais (ou praticamente iguais,
    #           dependendo de arredondamentos).
    primeira_prestacao = tabela["Prestação"].iloc[0]
    ultima_prestacao = tabela["Prestação"].iloc[-1]

    return {
        "primeira_prestacao": primeira_prestacao,
        "ultima_prestacao": ultima_prestacao,
        "total_pago": total_pago,
        "total_juros": total_juros,
    }


# ----------------------------------------------------------------------------
# CONFIGURAÇÃO BÁSICA DA PÁGINA STREAMLIT
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="Comparador de Financiamento - SAC x PRICE",
    page_icon="💰",
    layout="wide",
)


# ----------------------------------------------------------------------------
# SIDEBAR: ENTRADA DE DADOS DO FINANCIAMENTO
# ----------------------------------------------------------------------------
with st.sidebar:
    st.title("Parâmetros da Simulação")

    # Valor principal do financiamento.
    valor_financiamento = st.number_input(
        "Valor do financiamento (R$)",
        min_value=1000.0,
        value=300000.0,
        step=1000.0,
        format="%.2f",
        help="Valor total que será financiado (capital emprestado).",
    )

    # Taxa de juros mensal em percentual (o usuário digita em %, convertida para decimal).
    taxa_juros_percentual = st.number_input(
        "Taxa de juros mensal (%)",
        min_value=0.0,
        value=1.0,
        step=0.1,
        format="%.2f",
        help="Taxa de juros ao mês. Ex: 1,5 significa 1,5% ao mês.",
    )

    # Conversão da taxa de juros percentual para taxa em decimal.
    taxa_juros_mensal = taxa_juros_percentual / 100.0

    # Prazo em meses do financiamento.
    prazo_meses = st.number_input(
        "Prazo (meses)",
        min_value=1,
        max_value=600,
        value=240,
        step=1,
        help="Quantidade de meses do financiamento.",
    )

    # Botão que dispara o cálculo da simulação.
    calcular_simulacao = st.button("Calcular Simulação")


# ----------------------------------------------------------------------------
# TÍTULO PRINCIPAL E EXPLICAÇÃO CONCEITUAL (EDUCATIVA)
# ----------------------------------------------------------------------------
st.title("Comparador de Sistemas de Amortização: SAC x PRICE")

st.markdown(
    """
    ### Conceito dos Sistemas

    **SAC (Sistema de Amortização Constante)**  
    - A amortização (parte da prestação que devolve o capital) é **fixa** em todos os meses.  
    - Os juros são calculados sobre o saldo devedor, que vai caindo ao longo do tempo.  
    - Como os juros diminuem a cada mês e a amortização é constante, **a prestação total é decrescente**.  

    **PRICE (Sistema Francês)**  
    - A prestação total (soma de juros + amortização) é **fixa** ao longo de todo o prazo.  
    - No início, a maior parte da prestação é composta por juros e a amortização é pequena.  
    - Com o tempo, os juros diminuem e a amortização aumenta, mantendo a prestação constante.  

    Em geral, o **PRICE** tende a gerar **maior total de juros pagos** em comparação ao **SAC**, 
    pois o saldo devedor se reduz mais lentamente. Porém, no PRICE as parcelas são constantes, 
    o que facilita o planejamento do fluxo de caixa do tomador.
    """
)


# ----------------------------------------------------------------------------
# EXECUÇÃO DA SIMULAÇÃO QUANDO O USUÁRIO CLICA NO BOTÃO
# ----------------------------------------------------------------------------
if calcular_simulacao:
    # Chamamos as funções de cálculo das tabelas de amortização SAC e PRICE.
    tabela_sac = calcular_tabela_sac(valor_financiamento, taxa_juros_mensal, prazo_meses)
    tabela_price = calcular_tabela_price(valor_financiamento, taxa_juros_mensal, prazo_meses)

    # Calculamos os resumos financeiros de cada sistema.
    resumo_sac = calcular_resumo_financeiro(tabela_sac)
    resumo_price = calcular_resumo_financeiro(tabela_price)

    # Criamos as abas (tabs) de navegação da aplicação.
    aba_resumo, aba_sac, aba_price, aba_graficos = st.tabs(
        ["Resumo Comparativo", "Tabela SAC", "Tabela PRICE", "Gráficos"]
    )

    # ------------------------------------------------------------------------
    # ABA 1: RESUMO COMPARATIVO (CARDS)
    # ------------------------------------------------------------------------
    with aba_resumo:
        st.subheader("Resumo Comparativo entre SAC e PRICE")

        # Organizamos os "cards" em colunas lado a lado para SAC e PRICE.
        col_sac, col_price = st.columns(2)

        with col_sac:
            st.markdown("#### Sistema SAC")
            st.metric(
                label="Primeira Parcela (R$)",
                value=f"{resumo_sac['primeira_prestacao']:.2f}",
            )
            st.metric(
                label="Última Parcela (R$)",
                value=f"{resumo_sac['ultima_prestacao']:.2f}",
            )
            st.metric(
                label="Total Pago (R$)",
                value=f"{resumo_sac['total_pago']:.2f}",
            )
            st.metric(
                label="Total de Juros (R$)",
                value=f"{resumo_sac['total_juros']:.2f}",
            )

        with col_price:
            st.markdown("#### Sistema PRICE")
            st.metric(
                label="Primeira Parcela (R$)",
                value=f"{resumo_price['primeira_prestacao']:.2f}",
            )
            st.metric(
                label="Última Parcela (R$)",
                value=f"{resumo_price['ultima_prestacao']:.2f}",
            )
            st.metric(
                label="Total Pago (R$)",
                value=f"{resumo_price['total_pago']:.2f}",
            )
            st.metric(
                label="Total de Juros (R$)",
                value=f"{resumo_price['total_juros']:.2f}",
            )

        st.markdown(
            """
            **Interpretação Financeira:**  
            - Compare o **Total de Juros**: geralmente o SAC apresenta menor valor de juros totais.  
            - Observe o comportamento da **Primeira** e **Última Parcela**:  
                - No SAC, a primeira é maior e a última é menor (parcelas decrescentes).  
                - No PRICE, as parcelas são praticamente iguais (constantes).  
            """
        )

    # ------------------------------------------------------------------------
    # ABA 2: TABELA DETALHADA SAC
    # ------------------------------------------------------------------------
    with aba_sac:
        st.subheader("Tabela de Amortização - Sistema SAC")
        st.markdown(
            """
            Abaixo está a planilha completa de evolução do financiamento pelo sistema SAC.  
            Observe que a coluna de **Amortização** é constante e que a coluna de **Juros**
            diminui ao longo do tempo, fazendo com que a **Prestação** seja decrescente.
            """
        )

        # Exibimos a tabela SAC usando st.dataframe para permitir rolagem e ordenação.
        st.dataframe(tabela_sac.style.format({
            "Prestação": "R$ {:,.2f}".format,
            "Juros": "R$ {:,.2f}".format,
            "Amortização": "R$ {:,.2f}".format,
            "Saldo Devedor": "R$ {:,.2f}".format,
        }))

    # ------------------------------------------------------------------------
    # ABA 3: TABELA DETALHADA PRICE
    # ------------------------------------------------------------------------
    with aba_price:
        st.subheader("Tabela de Amortização - Sistema PRICE")
        st.markdown(
            """
            Abaixo está a planilha completa de evolução do financiamento pelo sistema PRICE.  
            Note que a **Prestação** é constante, mas a **Amortização** aumenta 
            e os **Juros** diminuem ao longo do tempo.
            """
        )

        st.dataframe(tabela_price.style.format({
            "Prestação": "R$ {:,.2f}".format,
            "Juros": "R$ {:,.2f}".format,
            "Amortização": "R$ {:,.2f}".format,
            "Saldo Devedor": "R$ {:,.2f}".format,
        }))

    # ------------------------------------------------------------------------
    # ABA 4: GRÁFICOS COMPARATIVOS
    # ------------------------------------------------------------------------
    with aba_graficos:
        st.subheader("Gráficos Comparativos")

        # Gráfico de linha: evolução do valor da PARCELA (Prestação) ao longo do tempo.
        st.markdown("#### Evolução da Prestação (SAC x PRICE)")

        # Criamos um DataFrame unificado contendo as prestações de ambos os sistemas.
        df_prestacoes = pd.DataFrame({
            "Mês": tabela_sac["Mês"],
            "Prestação SAC": tabela_sac["Prestação"],
            "Prestação PRICE": tabela_price["Prestação"],
        })

        # Para facilitar o uso no Plotly, transformamos em formato "longo" (long format).
        df_prestacoes_long = df_prestacoes.melt(
            id_vars="Mês",
            value_vars=["Prestação SAC", "Prestação PRICE"],
            var_name="Sistema",
            value_name="Valor da Prestação",
        )

        fig_prestacoes = px.line(
            df_prestacoes_long,
            x="Mês",
            y="Valor da Prestação",
            color="Sistema",
            title="Comparação da Evolução das Prestações",
            markers=True,
        )

        fig_prestacoes.update_layout(
            xaxis_title="Mês",
            yaxis_title="Valor da Prestação (R$)",
            legend_title_text="Sistema de Amortização",
        )

        st.plotly_chart(fig_prestacoes, use_container_width=True)

        st.markdown(
            """
            **Leitura do Gráfico:**  
            - A linha do **SAC** começa em um valor mais alto e vai caindo mês a mês.  
            - A linha do **PRICE** permanece praticamente horizontal, indicando parcelas constantes.
            """
        )

        # --------------------------------------------------------------------
        # Gráfico de composição da parcela (Juros x Amortização)
        # --------------------------------------------------------------------
        st.markdown("#### Composição da Parcela (Juros x Amortização)")

        # O usuário escolhe qual sistema deseja analisar na composição da parcela.
        sistema_escolhido = st.selectbox(
            "Escolha o sistema para visualizar a composição da parcela:",
            options=["SAC", "PRICE"],
        )

        if sistema_escolhido == "SAC":
            tabela_escolhida = tabela_sac.copy()
        else:
            tabela_escolhida = tabela_price.copy()

        # Preparamos os dados no formato longo para o gráfico de área empilhada.
        df_composicao = tabela_escolhida[["Mês", "Juros", "Amortização"]].melt(
            id_vars="Mês",
            value_vars=["Juros", "Amortização"],
            var_name="Componente",
            value_name="Valor (R$)",
        )

        fig_composicao = px.area(
            df_composicao,
            x="Mês",
            y="Valor (R$)",
            color="Componente",
            title=f"Composição da Prestação - Sistema {sistema_escolhido}",
        )

        fig_composicao.update_layout(
            xaxis_title="Mês",
            yaxis_title="Valor (R$)",
            legend_title_text="Componente da Prestação",
        )

        st.plotly_chart(fig_composicao, use_container_width=True)

        st.markdown(
            """
            **Interpretação:**  
            - Observe como a área relativa aos **Juros** diminui ao longo do tempo.  
            - A área relativa à **Amortização** aumenta, representando a devolução efetiva
              do capital emprestado.  
            - No PRICE, o crescimento da amortização é mais perceptível, pois as parcelas
              são fixas e a composição muda ao longo dos meses.
            """
        )

else:
    # Caso o usuário ainda não tenha clicado em "Calcular Simulação", exibimos
    # uma mensagem orientativa.
    st.info("Defina os parâmetros na barra lateral e clique em **Calcular Simulação** para gerar as tabelas e gráficos.")


