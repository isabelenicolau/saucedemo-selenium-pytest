# Automação de Testes E2E — SauceDemo

![Testes Automatizados E2E](https://github.com/isabelenicolau/saucedemo-selenium-pytest/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?logo=selenium&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Automation-0A9EDC?logo=pytest&logoColor=white)

Projeto de automação de testes End-to-End (E2E) para a aplicação web [SauceDemo](https://www.saucedemo.com/), desenvolvido com **Python**, **Selenium 4** e **Pytest**, aplicando o padrão **Page Object Model (POM)**, geração de relatórios HTML com evidências automáticas em falha e execução contínua via **GitHub Actions**.

---

## Tecnologias Utilizadas

* **Python 3.10**
* **Selenium 4** (WebDriver + gerenciamento nativo do ChromeDriver)
* **Pytest** (estrutura de testes, fixtures e hooks)
* **pytest-html** (relatório visual autocontido em HTML)
* **GitHub Actions** (CI/CD com upload de artefatos)

---

## Estrutura do Projeto

```text
saucedemo-selenium-pytest/
├── .github/
│   └── workflows/
│       └── ci.yml              # Pipeline de CI no GitHub Actions
├── docs/
│   └── jira-board.png          # Evidência do quadro Kanban no Jira
├── pages/                      # Page Objects (mapeamento e ações das telas)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/                      # Suítes de teste desacopladas de seletores
│   ├── test_login.py
│   └── test_checkout.py
├── conftest.py                 # Fixtures do WebDriver e hook de screenshot em falha
├── pytest.ini                  # Configurações padrão de execução e relatório HTML
├── requirements.txt            # Dependências do projeto
└── .gitignore
```

---

## Cenários Automatizados

### Autenticação (`tests/test_login.py`)
* `test_login_sucesso` — Login com credenciais válidas e redirecionamento para o catálogo de produtos.
* `test_login_senha_invalida` — Tentativa de login com senha inválida e validação da mensagem de erro.
* `test_login_campo_vazio` — Tentativa de login com campo de senha vazio e validação da obrigatoriedade.

### Fluxo de Compra E2E (`tests/test_checkout.py`)
* `test_compra_completa_sucesso` — Jornada completa de compra: login, adição de múltiplos produtos ao carrinho, validação do carrinho, preenchimento dos dados de checkout, revisão do pedido e confirmação final.

---

## Decisões Técnicas e Boas Práticas

* **Page Object Model (POM):** separação completa entre a lógica dos testes (`tests/`) e os seletores/interações do Selenium (`pages/`), facilitando a manutenção.
* **Esperas Explícitas (`WebDriverWait`):** sincronização baseada no estado real dos elementos e URLs, evitando o uso de `time.sleep()`.
* **Estabilidade no Chrome Headless (Prevenção de *Flaky Tests*):** execução em modo `--headless=new` com `--incognito` e desabilitação explícita do gerenciador de senhas e do detector de senhas vazadas do Chrome (`profile.password_manager_leak_detection: False`) no `conftest.py`, evitando que pop-ups nativos do navegador roubem o foco durante o preenchimento de formulários.
* **Evidências Automáticas em Falha:** hook `pytest_runtest_makereport` configurado para capturar screenshots automaticamente sempre que um teste falha, salvando a imagem em `screenshots/` e embutindo o print em Base64 diretamente no relatório HTML.
* **Integração Contínua (CI):** execução automática a cada `push` ou `pull request` na branch `main` (além de disparo manual via `workflow_dispatch`), disponibilizando o relatório `reports/report.html` e eventuais capturas de falha na seção **Artifacts** do GitHub Actions.

---

## Gestão do Projeto e Bugs Reportados

O desenvolvimento do framework foi organizado no Jira em formato Kanban, com rastreabilidade entre os cards e os commits do repositório (`SQ-1` a `SQ-9`), além do registro de defeitos funcionais encontrados durante os testes exploratórios.

![Quadro Kanban no Jira](docs/jira-board.png)

### Defeitos Mapeados (Testes Exploratórios)

| ID | Módulo | Descrição | Prioridade |
| :--- | :--- | :--- | :--- |
| **SQ-5** | Carrinho | Botão *Remove* permanece ativo após acionar *Reset App State* | Alta |
| **SQ-10** | Checkout | Sistema permite avançar para o checkout com o carrinho vazio | Alta |
| **SQ-12** | Checkout | Campo *Zip/Postal Code* aceita letras e caracteres especiais | Média |
| **SQ-13** | Catálogo Dinâmico | Catálogo *Spinner* permanece estático e não possui botão Add to cart | Baixa |
| **SQ-11** | Catálogo Dinâmico | Catálogo *Lazy Load* permanece estático e não possui botão Add to cart | Baixa |
| **SQ-14** | Catálogo Dinâmico | Catálogo *Slider* não possui botão Add to cart | Baixa |

---


## Como Executar Localmente

1. **Clone o repositório:**
```bash
git clone [https://github.com/isabelenicolau/saucedemo-selenium-pytest.git](https://github.com/isabelenicolau/saucedemo-selenium-pytest.git)
cd saucedemo-selenium-pytest
```

2. **Crie e ative o ambiente virtual:**
```bash
python3 -m venv venv
source venv/bin/activate
```
*(No Windows PowerShell, use `.\venv\Scripts\Activate.ps1`)*

3. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

4. **Execute a suíte de testes:**
```bash
pytest
```

Ao final da execução, o relatório visual será gerado em `reports/report.html`. Caso algum teste falhe, o screenshot da tela ficará salvo em `screenshots/` e anexado dentro do próprio relatório.

---

## Autora

**Isabele Nicolau Ribeiro** · [LinkedIn](https://www.linkedin.com/in/isabele-nicolau/) · [GitHub](https://github.com/isabelenicolau)