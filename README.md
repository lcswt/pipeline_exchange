# Pipeline de Dados - Cotação de Moedas

Pipeline ETL para extração, transformação e carregamento de dados de cotação de moedas, implementando arquitetura medalhão (Bronze, Silver, Gold).

O projeto visa coletar e analisar o cambio das moedas dos países do G8 em relaçõa ao dolar.

Obs: Como há países com moeda igual, Euro, os países foram agrupados, de forma que o Euro aparece apenas uma única vez.

## Estrutura do Projeto

O projeto foi estruturado de forma que a lógica fica concentrada no arquivo main.py facilitando a execução e orquestração do projeto.

```
projeto-final/
├── data/
│   ├── raw/        # Dados brutos (Bronze)
│   ├── silver/     # Dados transformados (Silver)
│   └── gold/       # Dados refinados (Gold)
├── src/
│   ├── extract/    # Módulos de extração
│   ├── transform/  # Módulos de transformação
│   └── config.py   # Configurações
├── logs/           # Logs do pipeline
├── tests/          # Testes unitários
├── view/           # Interface Streamlit
└── main.py         # Pipeline principal
```

## Camada Silver
No processamento da camada Silver, ocorre a limpeza de dados negativo, vazio, etc.

É efetuado o calculo das variações das cotações em função do tempo, de forma numérica e em porcentagem. Lembrando, sempre calculando a diferença em relação ao dia anterior.

O formato CSV foi escolhido para essa camada, por conta de facilidade de exportar e manupular dados, caso seja necessário, além de ser facilmente utilizado para alimentar bancos de dados.

## Configuração

1. **Instalar dependências:**
```bash
pip install -r requirements.txt
```

2. **Configurar variáveis de ambiente:**
Criar arquivo `.env` na raiz do projeto:
```
API_URL=https://api.exchangerate-api.com/v4/latest/USD
API_KEY=sua_chave_api_aqui
GEMINI_API_KEY=sua_chave_gemini_aqui
```

## Execução

### Pipeline Principal
```bash
python main.py
```

### Interface de Visualização
```bash
streamlit run view/streamlit.py
```

### Análise AI
```bash
python example_ai_analysis.py
```

### Testes
```bash
python -m pytest tests/
```

## Funcionalidades

- **Extração (Bronze)**: Coleta dados de API de cotação
- **Transformação (Silver)**: Calcula diferenças de cotação
- **Refinamento (Gold)**: Gera dados consolidados em Parquet
- **Análise AI**: Interpretação automática com Gemini AI
- **Logging**: Sistema completo de logs
- **Visualização**: Interface web com Streamlit

## Logs

Os logs são salvos em:
- `logs/pipeline.log` - Logs gerais
- `logs/errors.log` - Logs de erro

## AI

## Análise de Cotações de Moedas: Resumo de Mercado

A análise das cotações cambiais revela um cenário de mercado com **apreciação predominante** da maioria das moedas em relação à moeda base (assumida como o Dólar Americano - USD), mas com uma **exceção notavelmente volátil** no Peso Argentino.

---

### 1. Resumo das Principais Variações

A maioria das moedas listadas registrou **apreciação**, mas de forma geral, as variações percentuais foram **contidas**, concentrando-se abaixo de 1%.

* **Apreciações Notáveis:** O **Dólar Canadense (CAD)** teve a maior alta, aproximando-se de um ponto percentual ($+0,93\%$). Outras valorizações significativas incluem a **Rúpia Indiana (INR)** ($+0,69\%$) e o **Iene Japonês (JPY)** ($+0,48\%$).
* **Depreciações:** A queda mais expressiva é de longe a do **Peso Argentino (ARS)**. O Rublo Russo (RUB), o Rand Sul-Africano (ZAR) e o Peso Mexicano (MXN) também tiveram pequenas depreciações (todas abaixo de $-0,5\%$).
* **Estabilidade:** O **Dólar Americano (USD)** e o **Rial Saudita (SAR)** permaneceram inalterados.
* **Real Brasileiro (BRL):** O Real teve uma ligeira apreciação de **$+0,29\%$**.

---

### 2. Moedas com Maior Alta e Queda

| Categoria | Moeda | Variação Percentual | Destaque |
| :--- | :--- | :--- | :--- |
| **Maior Queda** 🔻 | **Peso Argentino (ARS)** | **$-9,07\%$** | Depreciação maciça, indicando uma forte instabilidade cambial ou evento de mercado específico. |
| **Maior Alta** ⬆️ | **Dólar Canadense (CAD)** | **$+0,93\%$** | Lidera o movimento de apreciação do grupo de moedas. |

---

### 3. Análise Geral do Mercado

O mercado, no período analisado, demonstra uma **tendência de fortalecimento** das moedas globais frente à moeda base, com **11 das 15 moedas** que variaram apresentando valorização.

1.  **Volatilidade Extrema:** A situação do **Peso Argentino (ARS)** é um ponto fora da curva, sugerindo pressões econômicas internas intensas, políticas cambiais ou reajustes de mercado muito bruscos. Esta queda domina o panorama de variação.
2.  **Apreciação Moderada:** Excluindo o ARS, o restante do mercado exibiu uma **estabilidade geral com leve tendência de alta**. As variações do Dólar Australiano (AUD, $+0,36\%$), Euro (EUR, $+0,26\%$) e Libra Esterlina (GBP, $+0,36\%$) são exemplos de uma movimentação positiva, porém modesta, em moedas de economias desenvolvidas.
3.  **Mercados Emergentes:** Moedas como a Rúpia Indiana (INR), a Lira Turca (TRY) e o Won Sul-Coreano (KRW) apresentaram apreciação, indicando um **sentimento de mercado ligeiramente otimista** em relação a esses mercados no período.