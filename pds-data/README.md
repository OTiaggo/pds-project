# Pipeline de Dados para o Sistema de PDS
>
> [Universidade Federal do Ceará (UFC)](https://www.ufc.br/)\
> [Departamento de Computação (DC)](https://dc.ufc.br/pt/)\
> Curso: Bacharelado em Ciência de Dados\
> Disciplina: Engenharia de Sistemas Inteligentes (CK0444 – 2025.2)\
> Professor: [Lincoln S. Rocha](http://lattes.cnpq.br/0656977742590515)\
> E-mail: <lincoln@dc.ufc.br>
>

A pipeline de dados ([pipeline.py](./src/pds/pipeline.py)) foi escrita para extrair (via [`pymetrix.py`](./src/pds/pymetrix.py)) e processar dados do repositório [scikit-learn](https://github.com/scikit-learn/scikit-learn). O propósito dessa pipeline é de criar, de forma automática, um dataset rotulado para ser usado no treinamento do modelo de ML para a Predição de Defeitos de Software (PDS) na base de código do projeto scikit-learn. O projeto `pds-data` segue a seguinte estrutura:

```bash
pds-data
├── src
│   └── pds
│       ├── __init__.py
│       ├── pipeline.py
│       └── pymetrix.py
├── tests
│   └── __init__.py
├── pyproject.toml
└── README.md
```

O dadaset gerado possui o seguinte esquema:

| Campo    |     Descrição                   |
|----------|:--------------------------------|
|`FILE`    | .py file unde consideration     |
| `LOC`    | Lines of Code                   |
| `COM`    | Lines of Comments               |
| `BLK`    | Lines of Blank                  |
| `NOF`    | Number of Functions             |
| `NOC`    | Number of Classes               |
| `APF`    | Average Parameters per Function |
| `AMC`    | Average Methods per Class       |
| `NER`    | Number of Exception Raises      |
| `NEH`    | Number of Exception Handlers    |
| `CYC`    | Cyclomatic Complexity           |
| `MAD`    | Max AST Depth                   |
| `BUG`    | Label: `1` buggy - `0` non-buggy|

Instruções para execução da pipeline de dados são dadas a seguir:

1. Crie um token de acesso no GitHub. Para isso, vá até "Settings" >> "Developer settings" >> "Personal access tokens" >> "Fine-grained personal access tokens" >> "Generate new token".

2. Instale o Poetry:

```bash
pip install poetry
```

3. Instale as dependências necessárias para rodar a pipeline de modelos: 

```bash
poetry install
```

4. Execute a pipeline e dados:

```bash
poetry run python -u -m pds.pipeline <GitHub Access Token>
```