
# Desafio War Estruturado

## Descrição da solução
Implementação do jogo War (simplificado) usando `collections.deque` para representar as filas de cartas de cada jogador.
O baralho é uma lista de 52 valores (2..14) e é embaralhado com `random.shuffle`. As cartas são distribuídas alternadamente.

### Estruturas usadas
- `deque` (fila) para as mãos dos jogadores e operações O(1) para popleft/append.

### Complexidade
- Cada operação de rodada é O(k) onde k é o número de cartas em disputa (em guerras pode crescer), mas as operações primárias (popleft/append) são O(1).
- Tempo: depende do número de rodadas; gasto por rodada é amortizado O(1) para movimentos simples.
- Espaço: O(1) extra além do baralho e filas O(n).

### Execução
```bash
python3 main.py [seed]
```

