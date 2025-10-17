# Analisador de Qualidade de Fraudes

Este projeto é uma solução simples em Python para automatizar a verificação de qualidade (conhecida como "duplo check") em análises de fraude, um processo comum em áreas de risco e segurança.

### O Problema

No meu trabalho como Analista de Fraudes, uma tarefa essencial e manual era o "duplo check" para garantir a qualidade e a consistência das decisões tomadas pela equipe. Este processo, geralmente realizado em planilhas, consumia um tempo valioso que poderia ser usado para análises mais complexas e investigações.

### A Solução

Desenvolvi este script em Python que automatiza essa validação de ponta a ponta. Ele lê uma exportação de dados (em formato `.csv`), compara a decisão inicial do analista com a decisão final da revisão e gera um relatório de performance instantaneamente.

**Funcionalidades:**
* Lê dados de um arquivo `.csv` com as colunas `numero_pedido`, `finalizacao_analista` e `finalizacao_final`.
* Compara as decisões para identificar acertos e reversões.
* Calcula o número total de análises corretas e revertidas.
* Apresenta uma taxa de acerto percentual da equipe.

### Tecnologias Utilizadas

* **Python:** A linguagem de programação principal.
* **Pandas:** Uma biblioteca poderosa para manipulação e análise de dados.

### Como Executar o Projeto

1.  Clone este repositório para a sua máquina local.
2.  Certifique-se de que você tem o Python instalado.
3.  Instale a dependência necessária (Pandas):
    ```bash
    pip install pandas
    ```
4.  Coloque o arquivo de dados `analise_qualidade.csv` na mesma pasta do script.
5.  Execute o script através do terminal:
    ```bash
    py validador.py
    ```
6.  O relatório de qualidade será exibido no terminal.