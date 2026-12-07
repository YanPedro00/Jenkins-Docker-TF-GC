# Temperature Converter

Projeto simples em Python para converter temperaturas entre Fahrenheit e Celsius, usado para demonstrar um pipeline Jenkins onde a etapa de **build** e a etapa de **teste** rodam em containers Docker isolados entre si.

## Estrutura

```
.
├── pyproject.toml                  # definição do pacote Python (setuptools)
├── Jenkinsfile                     # pipeline: stage Build -> stage Teste
├── docker/
│   ├── docker-compose.build.yml    # container isolado que compila e empacota (gera um .whl)
│   └── docker-compose.test.yml     # container isolado que instala o .whl e roda os testes
├── src/tempconverter/
│   └── converter.py                # fahrenheit_to_celsius / celsius_to_fahrenheit
└── tests/
    └── test_converter.py           # testes com pytest
```

## Funções

```python
from tempconverter.converter import fahrenheit_to_celsius, celsius_to_fahrenheit

fahrenheit_to_celsius(212)   # 100.0
celsius_to_fahrenheit(0)     # 32.0
```

## Rodando localmente (sem Jenkins)

```bash
# etapa de build: compila os fontes e gera dist/*.whl
docker compose -f docker/docker-compose.build.yml run --rm build

# etapa de teste: instala o .whl gerado e roda o pytest
docker compose -f docker/docker-compose.test.yml run --rm test
```

Cada comando sobe um container novo e isolado (imagem `python:3.12-slim`), que é removido ao final (`--rm`). Os dois containers só compartilham os arquivos do projeto via bind mount.

## Pipeline no Jenkins

O `Jenkinsfile` tem duas stages, cada uma chamando um dos `docker compose` acima:

1. **Build** - compila (`python -m compileall`) e empacota (`python -m build --wheel`).
2. **Teste** - instala o wheel gerado e roda `pytest`.

Se a etapa de Build falhar (por exemplo, erro de sintaxe no código), a etapa de Teste não é executada.
