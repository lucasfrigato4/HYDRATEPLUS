# 💧 HydratePlus (CLI Ecosystem)

## 📌 Descrição do Projeto
O HydratePlus é uma aplicação em linha de comando (CLI) desenvolvida em Python com o objetivo de ajudar usuários a monitorar e melhorar seus hábitos de hidratação diária. 

A aplicação permite registrar o consumo de água, definir metas diárias e acompanhar o progresso de forma prática e rápida, agora contando com persistência robusta de dados em nuvem e recomendações climáticas em tempo real.

---

## 👥 Integrantes do Grupo
* Lucas Frigato — RA: 22504839
* Alexandre Mendes — RA: 22453077

---

## 🎯 Problema Real
Muitas pessoas esquecem de beber água ao longo do dia, especialmente estudantes e profissionais que passam longos períodos focados em atividades no computador. Isso pode causar desidratação, fatigue e queda de desempenho.

---

## 💡 Solução Proposta
O HydratePlus oferece uma forma simples de:
* Registrar o consumo de água 💧
* Definir metas diárias customizadas ou baseadas em cálculo corporal
* Acompanhar o progresso em tempo real

Tudo isso por meio de uma interface leve e acessível via terminal, integrada a um ecossistema conectado globalmente.

---

## 🌤️ Integração com API Pública
O projeto possui integração com a API pública Open-Meteo, permitindo consultar a temperatura atual em tempo real. Com base nas condições climáticas, o sistema fornece recomendações adicionais de hidratação para o usuário, tornando a aplicação mais dinâmica e contextualizada.

* Dias muito quentes → Reforço na hidratação 🔥
* Temperaturas amenas → Manutenção da meta diária 💧

---

## 🗄️ Banco de Dados em Nuvem (Nova Stack)
A arquitetura do projeto evoluiu para abandonar o armazenamento estático local. Agora, o sistema utiliza o Supabase (DBaaS) com uma instância estável de banco de dados PostgreSQL na nuvem.
* Toda leitura (Read) e escrita (Create/Update) de dados de consumo e metas ocorrem de maneira síncrona diretamente no banco hospedado.
* Caso as chaves de conexão não sejam detectadas, o sistema conta com um mecanismo de fallback automático para o arquivo local data.json, garantindo a resiliência do software.

---

## ⚙️ Funcionalidades
* ✅ Adicionar consumo de água (em ml)
* ✅ Definir e atualizar meta diária
* ✅ Calculadora de meta de peso corporal ideal (v2)
* ✅ Visualizar progresso atual com barras de porcentagem
* ✅ Validação rígida de entradas inválidas no terminal
* ✅ Consulta de temperatura em tempo real via API pública Open-Meteo
* ✅ Recomendação de hidratação baseada no clima dinâmico
* ✅ Testes automatizados unitários e de integração
* ✅ Persistência global centralizada via banco Supabase

---

## 🛠️ Tecnologias Utilizadas
* Python 3.11
* Supabase Client (PostgreSQL Cloud)
* Flask (Camada de Serviço API/Web)
* Pytest (Suíte de testes automatizados)
* Ruff (Linting e análise estática de código)
* Requests (Consumo de API HTTP externa)
* Open-Meteo API
* Git e GitHub (Trabalho em equipe via Pull Requests e Code Review)
* GitHub Actions (Pipeline de CI integrada com travas de segurança)
* Vercel (Hospedagem do deploy da aplicação)

---

## 📦 Instalação e Configuração

1. Clone o repositório:
git clone https://github.com/lucasfrigato4/HYDRATEPLUS.git
cd HYDRATEPLUS

2. Instale as dependências necessárias:
python -m pip install -r requirements.txt

3. Configuração das Variáveis de Ambiente (.env):
Crie um arquivo chamado .env na raiz do projeto e adicione as suas credenciais de acesso ao banco de dados:
SUPABASE_URL=https://seu-projeto.supabase.co
SUPABASE_KEY=sua-chave-secreta-anon-public

---

## ▶️ Execução da Aplicação

### Interface CLI (Principal)
A interação principal do ecossistema, contendo os menus interativos e a calculadora corporal, roda localmente através do comando:
python -m src.app

### API Backend / Servidor Local
Para simular o comportamento do deploy web em ambiente local:
python api/index.py

---

## 🧪 Executar Testes
A pipeline do GitHub Actions roda automaticamente a suíte de testes a cada Pull Request aberto. Para executá-los localmente:
python -m pytest

---

## 🧹 Executar Lint
python -m ruff check .

---

## 🌐 Deploy & Aplicação Publicada

A camada servidora do projeto está publicada e disponível publicamente:
* Link Oficial do Deploy (Vercel): https://hydrateplus.vercel.app

> ⚠️ Nota de Arquitetura: Por se tratar de um ecossistema baseado em CLI (Interface de Linha de Comando), os menus dinâmicos e interativos de digitação operam no terminal. O deploy realizado na Vercel funciona como um painel visual unificado que consome as mesmas tabelas do Supabase em tempo real e exibe o progresso de consumo diário simultaneamente aos dados extraídos da API de clima externa.

---

## 📁 Estrutura Atualizada do Projeto
HydratePlus/
├── .github/
│   └── workflows/
│       └── ci.yml
├── api/
│   └── index.py
├── src/
│   ├── __init__.py
│   ├── app.py
│   ├── storage.py
│   └── weather.py
├── tests/
│   ├── __init__.py
│   ├── test_app.py
│   └── test_weather.py
├── .env
├── .gitignore
├── data.json
├── README.md
├── requirements.txt
└── VERSION
