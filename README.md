## Comparador de Sistemas de Amortização: SAC x PRICE

Aplicação web interativa em **Python + Streamlit** para comparar dois sistemas de amortização muito usados em financiamentos:

- **SAC** – Sistema de Amortização Constante  
- **PRICE** – Sistema Francês (parcelas fixas)

O projeto foi desenvolvido para a disciplina de **Administração Financeira** do curso de **Sistemas de Informação**, com foco em **entender a lógica financeira** por trás de cada sistema.

---

## 1. Pré‑requisitos

- **Python 3.10+** instalado
- Git instalado (opcional, mas recomendado)

As bibliotecas Python usadas são:

- `streamlit`
- `pandas`
- `numpy`
- `plotly`

---

## 2. Clonar o repositório (opcional)

Caso ainda não tenha o projeto localmente:

```bash
git clone https://github.com/SEU_USUARIO/TP2_ADM_FINANCEIRA.git
cd TP2_ADM_FINANCEIRA
```

> Substitua `SEU_USUARIO` pelo seu usuário do GitHub, se aplicável.

Se você já estiver na pasta do projeto (`/home/theo/TP2_ADM_FINANCEIRA`), pode ignorar este passo.

---

## 3. Criar e ativar o ambiente virtual

Para evitar conflitos com o Python do sistema, o ideal é usar um **ambiente virtual** dentro da pasta do projeto.

No terminal, dentro da pasta do projeto:

```bash
cd /home/theo/TP2_ADM_FINANCEIRA

python3 -m venv .venv
source .venv/bin/activate
```

No Windows (PowerShell), seria algo como:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Quando o ambiente virtual estiver ativo, o prompt geralmente mostra algo como:

```text
(.venv) usuario@maquina:~/TP2_ADM_FINANCEIRA$
```

---

## 4. Instalar as dependências

Com o ambiente virtual **ativado**, instale as bibliotecas necessárias:

```bash
pip install --upgrade pip
pip install streamlit pandas numpy plotly
```

> Dica: se quiser, você pode gerar um `requirements.txt` depois com `pip freeze > requirements.txt` para facilitar instalações futuras.

---

## 5. Executar a aplicação

A aplicação principal está no arquivo `app_financiamento.py`.

Ainda com o ambiente virtual **ativado**:

```bash
streamlit run app_financiamento.py
```

O Streamlit abrirá uma aba no navegador padrão (ou exibirá um link do tipo `http://localhost:8501` para você acessar).

---

## 6. Como usar a aplicação

A interface é dividida em **barra lateral (inputs)** e **abas (outputs)**.

### 6.1. Barra lateral (entrada de dados)

Na barra lateral, você define os parâmetros da simulação:

- **Valor do financiamento (R$)**: valor total do empréstimo/financiamento.  
- **Taxa de juros mensal (%)**: taxa de juros ao mês (ex.: 1,5% ao mês).  
- **Prazo (meses)**: quantidade de meses do financiamento.  
- **Botão “Calcular Simulação”**: dispara todos os cálculos e atualiza as abas.

---

## 7. Abas da aplicação

Após clicar em **“Calcular Simulação”**, são exibidas quatro abas principais:

### 7.1. Resumo Comparativo

Mostra, lado a lado, um **painel resumo** para cada sistema (SAC e PRICE), com os seguintes indicadores:

- **Primeira Parcela**  
- **Última Parcela**  
- **Total Pago** (soma de todas as prestações)  
- **Total de Juros** (soma de todos os juros pagos)  

Aqui você consegue ter, rapidamente, uma visão de:

- Qual sistema gera **menor total de juros**.  
- Como se comportam a **primeira** e a **última parcela** em cada sistema.  

### 7.2. Tabela SAC

Exibe a **planilha completa** de amortização pelo **Sistema SAC** (`st.dataframe`), com as colunas:

- `Mês`  
- `Prestação`  
- `Juros`  
- `Amortização`  
- `Saldo Devedor`  

Características financeiras importantes:

- A **amortização** é **constante** (mesmo valor todo mês).  
- Os **juros** caem ao longo do tempo, pois são calculados sobre o saldo devedor restante.  
- A **prestação** é **decrescente**.

### 7.3. Tabela PRICE

Exibe a planilha completa de amortização pelo **Sistema PRICE**:

- `Mês`  
- `Prestação`  
- `Juros`  
- `Amortização`  
- `Saldo Devedor`  

Características financeiras importantes:

- A **prestação** é **fixa** (constante ao longo do prazo).  
- No início, a parcela é composta majoritariamente por **juros** e pouca **amortização**.  
- Com o tempo, os **juros** diminuem e a **amortização** aumenta.

### 7.4. Gráficos

Nesta aba há dois blocos principais:

- **Gráfico de Linha – Evolução da Prestação (SAC x PRICE)**  
  - Compara, mês a mês, o valor da parcela em cada sistema.  
  - No **SAC**, a linha começa mais alta e vai caindo (parcelas decrescentes).  
  - No **PRICE**, a linha é praticamente horizontal (parcelas constantes).

- **Gráfico de Área – Composição da Parcela (Juros x Amortização)**  
  - Você escolhe qual sistema quer visualizar (**SAC** ou **PRICE**).  
  - Mostra, para cada mês, qual parte da prestação é **juros** e qual parte é **amortização**.  
  - Fica evidente como, com o tempo, a amortização cresce e os juros diminuem.

---

## 8. Lógica Financeira resumida

### SAC – Sistema de Amortização Constante

- A **amortização mensal** é calculada como:
  \\\\( \\text{Amortização} = \\dfrac{\\text{Valor do Financiamento}}{\\text{Número de Meses}} \\\\)
- Os **juros** de cada mês são calculados sobre o **saldo devedor do mês anterior**.  
- Como a amortização é fixa e o saldo cai mais rápido, o **total de juros pagos tende a ser menor**.

### PRICE – Sistema Francês

- A **prestação fixa (PMT)** é calculada pela fórmula de anuidade:
  \\\\[
  PMT = PV \\cdot \\frac{i(1 + i)^n}{(1 + i)^n - 1}
  \\\\]
  onde \\( PV \\) é o valor financiado, \\( i \\) é a taxa mensal e \\( n \\) é o número de meses.
- Juros sempre calculados sobre o saldo devedor anterior.  
- A amortização é a diferença entre a prestação fixa e os juros do mês.  
- Em geral, resulta em **maior total de juros** do que o SAC, mas com a vantagem de **parcelas constantes**.

---

## 9. Estrutura principal do projeto

- `app_financiamento.py` – código principal da aplicação Streamlit, com:
  - Função de cálculo da tabela **SAC**  
  - Função de cálculo da tabela **PRICE**  
  - Cálculo de totais de juros e pagamentos  
  - Interface Streamlit (sidebar, abas, gráficos)
- `.gitignore` – configurado para ignorar o diretório do ambiente virtual (`.venv/` etc.).

---

## 10. Como encerrar e reabrir o projeto

### Encerrar

- Pare o servidor do Streamlit (Ctrl + C no terminal).  
- Desative o ambiente virtual (opcional):

```bash
deactivate
```

### Reabrir em outro momento

```bash
cd /home/theo/TP2_ADM_FINANCEIRA
source .venv/bin/activate
streamlit run app_financiamento.py
```

---

Qualquer pessoa com Python instalado consegue clonar este repositório, instalar as dependências e reproduzir as simulações de forma visual, entendendo na prática a diferença entre **SAC** e **PRICE**.


