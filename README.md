# Análise de um Sistema de Dois Reatores e um Separador com Reciclo

Trabalho de Silas Henrique Alves Araújo para a disciplina **ENGF95 – Análise de Processos e Sistemas II**, do curso de Engenharia de Controle e Automação de Processos da Escola Politécnica da UFBA.

Este repositório caracteriza a dinâmica de um processo com dois reatores contínuos de tanque agitado (CSTRs) e um separador, ligados por uma corrente de reciclo, utilizando as ferramentas clássicas de análise de sistemas lineares.

## O sistema

O processo é baseado em Pourkargar, Almansoori e Daoutidis (2017). Nele ocorrem duas reações exotérmicas consecutivas, $A \rightarrow B \rightarrow C$, em que $B$ é o produto de interesse e $C$ é um subproduto. Uma corrente de reciclo retorna do separador ao primeiro reator, e uma corrente de purga evita o acúmulo de subprodutos.

<img src="figures/diagrama.svg" alt="Reactor-Separator Integrated Process Network"/>

## 📂 Estrutura do repositório

**A análise completa está nos notebooks da pasta [`src/`](src/).** É lá que estão as explicações, as equações, o código e os resultados: cada notebook mistura texto e código em Python, e o GitHub os renderiza direto no navegador, então não é preciso rodar nada para ler.

Os notebooks são numerados e devem ser lidos em ordem, porque um pode reaproveitar os resultados dos anteriores.

- **`src/` → notebooks em Python que explicam e resolvem cada etapa da análise (o conteúdo principal)**
- `pyproject.toml` → dependências e configuração do projeto, gerenciado com [uv](https://docs.astral.sh/uv/)
- `uv.lock` → versões exatas das dependências, geradas pelo uv, para reproduzir o mesmo ambiente
- `src/lib/` → funções auxiliares reutilizadas pelos notebooks
- `src/model/` → definição simbólica e implementação do modelo matemático do sistema
- `outputs/` → arquivos exportados por um notebook
- `figures/` → figuras geradas pelos notebooks e imagens usadas na documentação
- `LaTeX/` → código-fonte em LaTeX dos slides para o trabalho

## Considerações Finais

A análise, feita a partir do modelo linearizado em espaço de estados, mostrou que:

- O sistema pode ser descrito por diferentes representações equivalentes, inclusive em tempo discreto, sem perda de informação relevante sobre a dinâmica;
- o sistema é controlável e observável, viabilizando o projeto de controladores por realimentação de estados e de observadores a partir de medidas parciais;
- O controle regulatório proporcional leva o processo de volta ao ponto de operação após uma perturbação em $T_1$;
- com ação integral, o sistema aumentado (12 estados) também é controlável. As frações molares $x_{B1}$, $x_{B2}$ e $x_{B3}$ seguem referências em degrau com erro nulo em regime permanente, mesmo com o controlador aplicado à planta não linear;
- o observador com ganho $\mathbf{K}_o$ escolhido manualmente tem erro de estimação estável e acompanha a planta não linear, mas apresenta _offset_, causado pelo descasamento entre modelo linear e planta e pela ausência de ação integral;
- o filtro de Kalman, com ganho calculado a cada amostra a partir das covariâncias $\mathbf{Q}$ e $\mathbf{R}$, atenua o ruído de medição nas temperaturas e estima bem as frações molares dos reatores. Nas frações molares do separador permanece um _offset_, provavelmente pelo mesmo motivo de modelo linearizado.

De forma geral, as ferramentas clássicas de sistemas lineares descrevem bem a dinâmica do sistema reator-separador com reciclo, com a limitação de que o modelo linearizado perde precisão longe do ponto de operação.

Como trabalhos futuros, sugere-se estruturas de estimação de estados com ação integral ou que incorporem a não linearidade (como o filtro de Kalman estendido), e a linearização em mais de um ponto de operação.

## Referência

- Pourkargar, D. B., Almansoori, A., & Daoutidis, P. (2017). Distributed model predictive control of process networks: Impact of control architecture. _IFAC-PapersOnLine_, 50(1), 12452–12457. [https://doi.org/10.1016/j.ifacol.2017.08.1920](https://doi.org/10.1016/j.ifacol.2017.08.1920)
