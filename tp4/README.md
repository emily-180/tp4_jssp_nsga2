# TP-IV – Job Shop biobjetivo com NSGA-II

**Grupo:** Arielce Pereira, Emily Ferreira e Linicker Ostroski · **Disciplina:** Tópicos Especiais I · **Prof.:** Matheus Guedes

## Objetivos

1. **Makespan** (o mesmo do TP-II/III): instante em que o último job termina.
2. **Atraso total ponderado**: soma de peso × atraso de cada job que termina depois do prazo.

Prazos: d_j = ⌊1,3 × (soma das durações do job j)⌋ e pesos 1, 2 e 4, seguindo Pinedo e Singer (1999),
"A shifting bottleneck heuristic for minimizing the total weighted tardiness in a job shop",
Naval Research Logistics, 46(1), 1–17. Pesos sorteados com semente 2026 (no artigo: 20% / 60% / 20%).

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `nsga2_jssp.py` | Problema biobjetivo e execução do NSGA-II (pymoo) |
| `graficos_pareto.py` | Tabela de dominância e gráfico da fronteira de Pareto |
| `comum.py` | Leitura da instância e decodificador (reaproveitados do TP-III) |
| `instancias/ft06.txt` | Instância ft06 (Fisher & Thompson, 1963) |
| `resultados/` | JSON com a fronteira, CSV da tabela e PNG do gráfico |

## Como executar

```
pip install pymoo matplotlib
python3 nsga2_jssp.py        # ~10 s
python3 graficos_pareto.py
```

Parâmetros do NSGA-II: população 150, 400 gerações, semente 1, operadores padrão do pymoo
para variáveis reais (cruzamento SBX e mutação polinomial). Representação por random keys.
