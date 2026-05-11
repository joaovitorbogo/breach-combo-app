# Underworld Breach + Brain Freeze Combo Calculator 🧙‍♂️🔥

Uma ferramenta web interativa e precisa para simular e otimizar o combo de **Underworld Breach**, **Brain Freeze** e **Lotus Petal** (ou **Lion's Eye Diamond**) no Magic: The Gathering.

![Status do Projeto](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Interface-Streamlit-red)

## 🚀 Funcionalidades

- **Simulação Estrita de Regras:** Baseado no *Commander Spellbook*, respeitando custos de exílio (Escape) e Storm Count.
- **Modos de Artefato:** Suporte total para loops de **Lotus Petal** (custo 9 de exílio/loop) e **Lion's Eye Diamond (LED)** (custo 6 de exílio/loop).
- **Localização de Peças:** Escolha se as peças do combo começam na **Mão**, **Campo** ou **Cemitério**, afetando o Storm e os custos do Ciclo 1.
- **Otimização de Mana:** O sistema utiliza mana azul inicial para reduzir casts desnecessários e economizar combustível no cemitério.
- **Sustentação Inteligente (Self-Mill):** Calcula automaticamente a quantidade mínima de cópias de *Brain Freeze* em si mesmo para manter o loop infinito (alvo de 9 cards).
- **Redutor de Custo:** Opção para simular o combo com redutores de mana (Brain Freeze custando 1).
- **Diagnóstico de Falha:** Mensagens claras que explicam se o combo parou por falta de cemitério, deck out ou se os oponentes ainda tinham cartas.
- **Dashboard Visual:** Gráficos interativos em Plotly mostrando o esgotamento dos decks em tempo real.

## 🛠️ Como Rodar o Projeto

### Pré-requisitos
- Python 3.10 ou superior.
- Pip instalado.

### Instalação
1. Clone o repositório ou baixe os arquivos.
2. Navegue até a pasta do projeto:
   ```powershell
   cd BreachComboApp
   ```
3. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```

### Execução
Inicie o servidor do Streamlit:
```powershell
streamlit run app.py
```
O aplicativo abrirá automaticamente no seu navegador em `http://localhost:8501`.

## 🧠 A Lógica do Combo

### O "Número Mágico" de 9
Para o loop de **Lotus Petal**, o custo de sustentação é de **9 cartas de exílio** (2 Petals + 1 Brain Freeze). 
A cada ciclo, o simulador garante que:
`Cemitério Final = (Cemitério Inicial - Gasto Exílio) + Self-Mill >= 9`

### Distribuição de Mill
O mill é tratado em blocos atômicos de **3 cartas** (por cópia do Brain Freeze). O sistema prioriza:
1. Preencher seu cemitério até ter 9 cartas "filler".
2. Enviar todo o excedente para os oponentes (Oponente 1 > Oponente 2 > Oponente 3).

## 📄 Arquivos do Projeto
- `app.py`: O núcleo da simulação e interface web.
- `requirements.txt`: Dependências do projeto (Streamlit, Pandas, Plotly).
- `README.md`: Este guia detalhado.

---
Desenvolvido para entusiastas de Commander e cEDH. 🃏
