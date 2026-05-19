# Lógica do Sistema

## 1. Entrada de Dados

O sistema solicita:

- Nome do usuário
- Tipo de usuário
- Tempo da recarga

Exemplo:

```python
nomeUser = input("Digite o nome do usuário: ")
```

---

## 2. Validação do Tipo de Usuário

O programa utiliza um `while` para repetir a pergunta até o usuário informar uma opção válida.

```python
while True:
```

Opções disponíveis:

- `1` → Comum
- `2` → Premium

A validação acontece através do `if`:

```python
if tipo == "1" or tipo == "2":
```

---

## 3. Validação do Tempo de Recarga

O sistema também verifica se o tempo digitado é maior que zero.

```python
if tempo > 0:
```

Caso contrário, o usuário deve informar novamente.

---

## 4. Simulação da Sessão de Recarga

A recarga é simulada utilizando um `for`.

```python
for minuto in range(1, tempo + 1):
```

A cada minuto:

- O sistema adiciona `0.5 kWh`
- Mostra o progresso da recarga

```python
energiaTotal += 0.5
```

---

# Controle de Energia

A energia consumida é armazenada na variável:

```python
energiaTotal = 0
```

A cada minuto da simulação, o valor aumenta em `0.5 kWh`.

Exemplo:

| Tempo | Energia |
|------|------|
| 1 min | 0.5 kWh |
| 2 min | 1.0 kWh |
| 3 min | 1.5 kWh |

---

# Cálculo da Tarifação

O valor padrão do kWh é:

```python
valorPorKwh = 1.20
```

Usuários Premium recebem 15% de desconto:

```python
if tipo == "2":
    valorPorKwh = valorPorKwh * 0.85
```

O valor total é calculado com:

```python
valorTotal = energiaTotal * valorPorKwh
```

---

# Relatório Final

Ao final da execução, o sistema exibe:

- Nome do usuário
- Tipo de usuário
- Tempo de recarga
- Energia consumida
- Valor por kWh
- Valor total da sessão

Exemplo:

```python
Usuário: Rafael
Tipo de usuário: Premium
Tempo de recarga: 10 minutos
Energia consumida: 5.0 kWh
Valor por kWh: R$ 1.02
Valor total: R$ 5.10
```

---

# Estruturas Utilizadas

## Estruturas Condicionais

Utilizadas para:

- Validar opções
- Aplicar desconto
- Definir o tipo de usuário

Exemplo:

```python
if tipo == "2":
```

---

## Estruturas de Repetição

### `while`

Usado para repetir perguntas até que o usuário digite corretamente.

### `for`

Usado para simular o carregamento minuto a minuto.

---
