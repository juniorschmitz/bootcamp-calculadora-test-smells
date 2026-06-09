# Calculadora Pytest

Projeto simples de uma calculadora em Python com testes automatizados usando `pytest`.

## Estrutura do projeto

- `calculadora.py`: classe `Calculadora` com métodos para operações básicas:
  - `somar(a, b)`
  - `subtrair(a, b)`
  - `multiplicar(a, b)`
  - `dividir(a, b)`
- `tests.py`: suíte de testes `pytest` para validar o comportamento da calculadora.

## Requisitos

- Python 3
- `pytest`

## Instalação

1. Crie um ambiente virtual (recomendado):

```bash
python -m venv venv
```

2. Ative o ambiente virtual:

No Windows:

```bash
venv\Scripts\activate
```

3. Instale o `pytest`:

```bash
pip install pytest
```

## Como executar

No diretório do projeto, execute:

```bash
pytest
```

Isso irá rodar todos os testes definidos em `tests.py`.

## Bad smells intencionais

Este projeto inclui alguns "bad smells" de teste e design de código de forma proposital, para fins de aprendizado:

- `tests.py` usa variáveis globais (`resultado_global`) entre testes, o que cria dependências implícitas e torna a suíte frágil.
- Há um `time.sleep(2)` em `testCalculadora`, o que torna o teste mais lento e menos determinístico.
- O teste `test_bug` captura qualquer exceção sem verificar o tipo ou a mensagem, o que oculta falhas reais.
- Existe um teste marcado com `@pytest.mark.skip`, mostrando um caso de teste conhecido como problemático ou ainda a ser corrigido.
- O design da classe `Calculadora` é simples demais e não trata todos os casos de borda além da divisão por zero.

Esses elementos são intencionais para mostrar como uma suíte de testes pode ficar difícil de manter e diagnosticar.

## Exemplo de uso

```python
from calculadora import Calculadora

calc = Calculadora()
print(calc.somar(2, 3))  # 5
print(calc.dividir(10, 2))  # 5.0
```
