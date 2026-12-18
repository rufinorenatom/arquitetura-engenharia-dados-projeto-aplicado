# Arquitetura e Engenharia de Dados - Projeto Aplicado

## Auditória em Requisições de APIs

### Relatório de Projeto Aplicado desenvolvido para fins de conclusão do curso de Engenharia e Arquitetura de Dados.

#### 1. CANVAS do Projeto Aplicado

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
        
