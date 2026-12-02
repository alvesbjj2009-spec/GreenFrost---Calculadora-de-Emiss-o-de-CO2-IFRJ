# GreenFrost

## Metodologia de cálculo

O GreenFrost estima as emissões de CO₂ associadas ao consumo de energia elétrica, incluindo o funcionamento dos aparelhos de ar-condicionado do campus.

### Premissas adotadas

- Tempo de funcionamento diário: 6 horas.
- Dias de funcionamento por mês: 26 dias.
- Tempo de funcionamento mensal estimado: 156 horas.
- Potência elétrica dos equipamentos expressa em watts (W).
- Consumo de energia expresso em quilowatt-hora (kWh).
- Emissões expressas em quilogramas de CO₂.
- Fator de emissão adotado: 0,0461 kg de CO₂/kWh, correspondente à média anual do SIN de 2025.

### Fórmulas utilizadas

**Consumo energético:**

Consumo (kWh) = (Potência × Horas de funcionamento) / 1000

**Emissão de carbono:**

Emissão (kg de CO₂) = Consumo × Fator de emissão

### Limitações

Os resultados representam estimativas baseadas nos parâmetros informados, podendo variar conforme o tempo real de funcionamento dos equipamentos e o fator de emissão do sistema elétrico brasileiro.

## Tecnologias utilizadas

- HTML5, CSS3 e JavaScript — frontend.
- Python e Flask — backend e API.
- MySQL — banco de dados relacional.
- MySQL Workbench 8.0 — modelagem e gerenciamento do banco de dados.
- Python-dotenv — gerenciamento das variáveis de ambiente.

## Instalação e execução

### 1. Pré-requisitos

- Python 3
- MySQL Server 8.0
- MySQL Workbench

### 2. Configuração do banco de dados

Abra o MySQL Workbench utilizando uma conexão administrativa
e execute o arquivo `database.sql` para criar o banco de dados
e suas respectivas tabelas.

### 3. Criação do usuário da aplicação

Execute os seguintes comandos no MySQL Workbench:

```sql
CREATE USER 'greenfrost'@'localhost'
IDENTIFIED BY 'SUA_NOVA_SENHA';

GRANT SELECT, INSERT
ON calculadora_ifrj.*
TO 'greenfrost'@'localhost';

SHOW GRANTS FOR 'greenfrost'@'localhost';
```

Substitua `SUA_NOVA_SENHA` por uma senha de sua escolha.

O usuário possui permissões limitadas à consulta e inserção
de registros, seguindo o princípio do menor privilégio.

### 4. Instalação das dependências

No terminal, dentro da pasta principal do projeto, execute:

```bash
python -m pip install -r requirements.txt
```

### 5. Configuração das variáveis de ambiente

Crie uma cópia do arquivo `.env.example` com o nome `.env`
e configure as seguintes variáveis:

```env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=greenfrost
MYSQL_PASSWORD="SUA_NOVA_SENHA"
MYSQL_DATABASE=calculadora_ifrj
```

Utilize a mesma senha definida durante a criação do usuário
no MySQL.

O arquivo `.env` contém informações privadas e não deve
ser compartilhado ou publicado no GitHub.

### 6. Execução da aplicação

Execute o seguinte comando no terminal:

```bash
python app.py
```

Acesse a aplicação pelo navegador:

http://127.0.0.1:5000/

A aplicação será executada em um ambiente local.

## Banco de dados

O banco de dados `calculadora_ifrj` é composto por três tabelas:

- `calculos`: armazena as informações gerais de cada cálculo.
- `calculo_energia`: armazena os dados específicos de consumo energético.
- `calculo_ar_condicionado`: armazena a potência, o tempo de funcionamento e o consumo dos aparelhos de ar-condicionado.

As tabelas são relacionadas por meio de chaves primárias e estrangeiras.

## Referências

- Governo Federal. Plano de Ação pelo Resfriamento
  e Combate ao Calor Extremo (PNAR).
- https://brasilparticipativo.presidencia.gov.br/processes/pnar/f/6104/proposals/196522