1. Agente de "Sanidade" de Metadados e Qualidade (Data Observability)
Em grandes plataformas de dados, garantir que o Schema e a qualidade dos dados seguem o padrão é um desafio constante.

O Exercício: Crie um agente que recebe um schema de uma tabela Delta ou um conjunto de colunas via JSON e deve:

Verificar se as descrições das colunas são semanticamente corretas.

Sugerir testes de qualidade (Great Expectations ou Soda) baseados no nome e tipo da coluna (ex: se a coluna é score_fraude, sugerir um teste de range entre 0 e 1000).

Identificar possíveis colunas de PII (dados sensíveis) que não estão devidamente tageadas.

Stack Sugerida: Framework Agno (antigo Phidata), integração com DuckDB ou catálogos de metadados.

2. Agente Analista de Logs de Ingestão e Erros de Spark
Logs de jobs Spark que falham podem ser densos e difíceis de interpretar para quem está no suporte de N1.

O Exercício: Desenvolver um agente capaz de ler um stack trace de erro do Spark (ex: Out of Memory, Broadcast Join failure ou Skewness detected).

O agente deve "entender" o erro e buscar em uma base de conhecimento (pode ser um RAG com a documentação interna ou StackOverflow) a solução.

Ele deve sugerir a alteração específica no spark-submit (ex: aumentar spark.sql.autoBroadcastJoinThreshold).

Foco: RAG (Retrieval-Augmented Generation) focado em logs técnicos.

3. Agente Investigador de Fraude "Human-in-the-Loop"
Simular o workflow de um analista de fraude que precisa consolidar dados de várias fontes para tomar uma decisão.

O Exercício: Crie um agente que atua como um "assistente de investigação".

Ferramenta 1 (Tool Calling): O agente consulta uma API (simulada) para buscar o histórico de transações de um CPF.

Ferramenta 2: O agente consulta uma lista negra (Blacklist) ou um serviço de geolocalização de IP.

Ação: O agente deve cruzar essas informações e redigir um parecer técnico explicando por que aquela transação é suspeita, em vez de apenas dar um score.

Desafio: Trabalhar com Tool Calling (funções que o agente chama para buscar dados externos).

4. Agente "Arquiteto" de Pipelines de Dados
Para um Tech Lead, a governança e o design de novos fluxos de dados são cruciais.

O Exercício: Um agente que recebe um requisito de negócio em linguagem natural (ex: "Preciso de um pipeline que leia do Kafka as transações da ClearSale, faça um join com os dados cadastrais da Serasa no S3 e salve no Delta Lake em Silver").

O agente deve gerar o código PySpark base seguindo as melhores práticas da sua plataforma.

Ele deve listar as permissões de IAM/S3 necessárias para essa operação.

Foco: Geração de código estruturado e validação de arquitetura.