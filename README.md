# Arquitetura e Engenharia de Dados - Projeto Aplicado

## Auditória em Requisições de APIs

### Relatório de Projeto Aplicado desenvolvido para fins de conclusão do curso de Engenharia e Arquitetura de Dados.

### 1. CANVAS do Projeto Aplicado

#### 1.1. Desafio

#### 1.1.1 Análise de Contexto

Com a evolução da arquitetura de sistemas de silos monolíticos para estruturas distribuídas, orientadas a serviços. APIs passaram a ser componentes essenciais, atuando como conectores entre sistemas internos, parceiros externos e aplicações cliente. Essa integração viabilizou escalabilidade, reutilização de funcionalidades e aceleração de novos modelos de negócio — da automação de processos ao consumo de microsserviços em tempo real.

Com essa evolução, os ambientes corporativos se tornaram mais expostos. Cada endpoint de uma API representa uma possível superfície de ataque, e a troca constante de dados aumentou a atratividade para cibercriminosos. Os ataques não são mais genéricos, mas sim direcionados, explorando falhas em autenticação, permissões excessivas, e injeções por meio de requisições manipuladas.

A segurança deixou de ser periférica e passou a integrar o design das aplicações. Estratégias como API Gateway, rate limiting, OAuth 2.0, tokenização e Zero Trust se tornaram padrões. Mas proteger é apenas parte da equação.

A detecção e análise de ameaças evoluíram para além dos firewalls. Cada requisição recebida por uma API é um vetor de informação. Logs de acesso, payloads incomuns, variações no header HTTP, e até mudanças nos padrões de tempo de resposta podem indicar comportamento suspeito.

Neste sentindo, é fundamental dispor de ferramentas para analisar os dados das requisições de APIs para permitir a identificação de um ataque em tempo real e adotar uma abordagem baseada em observabilidade e inteligência aplicada aos dados transacionas das APIs.

#### 1.1.2. Justificativas

- Facilitar a análise dos dados das requisições nas APIs;
- Permitir a identificação de requisições suspeitas;
- Analisar o comportamento padrão de requisições autenticas;
- Melhorar a documentação de vulnerabilidades para o time de engenharia;
- Melhorar a segurança das APIs expostas.

![Canvas de Proposta de Valor](assets/img/canva.png)

#### 1.1.4. Hipóteses

<table style="width:100%; text-align: center;">
  <tr style="font-weight:bold">
        <td rowspan="2">Observação</td>
        <td rowspan="2">Descrição da Hipótese</td>
        <td colspan="3">Criterização</td>
        <td rowspan="2">Somatório</td>
        <td rowspan="2">Priorização</td>
        <td rowspan="2">
        	Grau de Risco <br>
            (Baixo, Médio, Alto)
        </td>
    </tr>
    <tr style="font-weight:bold">
        <td>Gravidade (G) <br> 1 a 5</td>
        <td>Urgência (U) <br> 1 a 5</td>
        <td>Tendência (T) <br> 1 a 5</td>
    </tr>
    <tr>
    	<td style="font-weight:bold">Análise manual dos <br>dados das requisições</td>
        <td style="font-weight:bold">Ausência de <br>mecanismos <br>automatizados <br>de coleta e <br>análise de dados</td>
        <td>5</td>
        <td>5</td>
        <td>5</td>
        <td>15</td>
        <td>Alto</td>
        <td>Alto</td>
    </tr>
    <tr>
    	<td style="font-weight:bold">Dificuldade para <br>identificar <br>comportamentos <br>suspeitos nas <br>requisições</td>
        <td style="font-weight:bold">Quantidade de <br>requisições <br>elevadas <br>dificultam a <br>identificação de <br>padrões</td>
        <td>5</td>
        <td>4</td>
        <td>5</td>
        <td>14</td>
        <td>Médio</td>
        <td>Médio</td>
    </tr>
    <tr>
    	<td style="font-weight:bold">Dificuldade na <br>comunicação das <br>vulnerabilidades <br>para os times de <br>engenharia</td>
        <td style="font-weight:bold">Falta de <br>evidências e <br>riqueza de <br>detalhes nas <br>documentações <br>enviadas aos <br>times de <br>engenharia</td>
        <td>4</td>
        <td>3</td>
        <td>4</td>
        <td>11</td>
        <td>Baixo</td>
        <td>Baixo</td>
    </tr>
</table>
        
#### 1.2. Solução

#### 1.2.1. Objetivo SMART

Até 24 de agosto de 2025, implementar uma solução que faça a ingestão e o processamento de 100% dos logs de requisições das APIs em um data lake centralizado, usando Apache Kafka para streaming, Apache Spark para processamento em lote e em tempo real, e Apache Airflow para orquestração, de modo a alimentar um dashboard no Grafana com as métricas de volume de requisições, taxa de erros e latência médias. A solução deverá garantir cobertura mínima de 95% dos logs coletados e tempo de atualização do dashboard de, no máximo, 5 minutos, capacitando as equipes de segurança e DevOps a monitorar proativamente o desempenho e detectar anomalias em tempo real.

#### 1.2.2. Escopo do Projeto

**Objetivos**

- Gerar logs "Mockados" para representar os logs reais;
- Processar, armazenar e enriquecer esses logs em um **data lake** centralizado;
- Orquestrar pipelines de dados com cadência definida;
- Expor métricas chave em **dashboard** do **Grafana**;
- Garantir SLA de atualização do **dashboard** de até 5 minutos.

**Premissas**

- Logs "mockados" gerados em arquivos;
- A equipe tem conhecimentos básicos em **Apache Kafka**, **Spark**, **Airflow** e **Grafana**;
- Infraestrutura on-primeses para **data lake** e **clusters**.

**Restrições**

- Prazo máximo para entrega do **MVP** do **dashboard** até 24 de agosto de 2025;
- Uso obrigatório de ferramentas **open source** aprovadas (**Kafka**, **Spark**, **Airflow** e **Grafana**);
- Limite de ingestão inicial de até 5.000 requisições por segundo com possibilidade de escalonamento futuro;
- Processamento em lote não deve ocorrer em horário comercial.

**Fora do Escopo**

- Desenvolvimento ou alteração de APIs produtoras de logs (exceto API para a geração dos logs "mockados");
- **Dashboard** para métricas de negócio (apenas indicadores operacionais e de segurança).

**Recursos**

##### 1. Infraestrutura

##### 1.1. Servidor on-primese
##### 1.2. **Data Lake HDFS**
##### 1.3. **Cluster** de processamento distribuído **Apache Spark**
##### 1.4. Broker de mensagens **Apache Kafka**
##### 1.5. Orquestrador de workflows **Apache Airflow**
##### 1.6. Ferramenta de Observabilidade **Grafana**

##### 2. Ferramentas e Tecnologias


<table style="width:100%;">
  <tr style="font-weight:bold">
        <td>Categoria</td>
        <td>Ferramenta/Serviço</td>
    </tr>
    <tr>
    	<td>Geração de Logs</td>
        <td>Python, Faker</td>
    </tr>
    <tr>
    	<td>Ingestão de Dados</td>
        <td>Apache Kafka, Kafka Connect</td>
    </tr>
    <tr>
    	<td>Processamento</td>
        <td>Apache Spark</td>
    </tr>
    <tr>
    	<td>Orquestração</td>
        <td>Apache Airflow</td>
    </tr>
    <tr>
    	<td>Armazenamento</td>
        <td>Data Lake HDFS</td>
    </tr>
    <tr>
    	<td>Observabilidade</td>
        <td>Grafana</td>
    </tr>
</table>

**Requisitos Técnicos**

##### 1. **Funcionais**
##### 1.1. Ingestão de logs em tempo real e em lote
##### 1.2. Enriquecimento de dados
##### 1.3. Armazenamento em camadas (**raw**, **enriched** e **curated**)
##### 1.4. Geração de métricas agregadas (volume, erros e latência)
##### 1.5. Atualização do dashboard com intervalo máximo de 5 minutos

##### 2. **Não Funcionais**
##### 2.1. Escalabilidade: suportar até 5.000 requisições por segundo
##### 2.2. Alta disponibilidade: tolerância a falhas nos componentes críticos
##### 2.3. Performance: tempo de processamento por lote menor que 2 minutos
##### 2.4. Observabilidade: logs, métricas e tracing integrados

##### 3. Equipe
##### 3.1. Um engenheiro de dados com experiência em Kafka, Spark e Airflow
##### 3.2. Um analista de segurança para validação

**Entregáveis**

- Pipeline de ingestão em Kafka com documentos de configuração;
- Jobs Spark (stream e batch) documentados e versionados;
- DAGs Airflow para orquestração de workloads;
- Data Lake estruturado com camada raw, enriched e curated;
- Dashboard Grafana com três painéis: volume, erros e latência.

