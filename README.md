# Job Shop biobjetivo com NSGA-II
 
Otimização multiobjetivo do **Job Shop Scheduling Problem** com o algoritmo evolutivo **NSGA-II**.
 
Em vez de buscar uma única solução, o algoritmo encontra a **fronteira de Pareto** entre dois objetivos que competem entre si:
 
1. **Makespan:** instante em que o último job termina
2. **Atraso total ponderado:** soma de peso × atraso dos jobs que terminam depois do prazo
 
Os prazos e pesos seguem Pinedo e Singer (1999). A instância usada é a clássica ft06 (Fisher & Thompson, 1963).
 
## Resultado
 
O NSGA-II gerou um conjunto de soluções não dominadas, que mostram o custo de reduzir um objetivo à custa do outro. Por exemplo, uma solução com makespan 55 tem atraso ponderado 153, e outra com makespan 56 reduz o atraso para 149.
 
![Fronteira de Pareto](tp4/resultados/fronteira_pareto.png)
 
A tabela de dominância completa está em [`tp4/resultados/`](tp4/resultados).
 
## Como executar
 
```bash
cd tp4
pip install pymoo matplotlib
python3 nsga2_jssp.py        # cerca de 10 s
python3 graficos_pareto.py
```
 
Parâmetros: população 150, 400 gerações, representação por random keys, cruzamento SBX e mutação polinomial. Mais detalhes no [README da pasta tp4](tp4/README.md).
 
## Tecnologias
 
Python · pymoo · Matplotlib
 
## Equipe
 
Arielce Pereira, Emily Ferreira e Linicker Ostroski. Trabalho da disciplina Tópicos Especiais I (prof. Matheus Guedes), Sistemas de Informação, IFSULDEMINAS Machado.
 
