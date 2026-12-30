# hub

Automação em Python de relatórios de indicadores criminais: consulta o banco PostgreSQL, calcula os comparativos e gera PDFs, apresentações e planilhas.

> Este repositório contém somente código. Não há dados reais nem credenciais. O `meta.xlsx` tem **valores fictícios**, e o logotipo e os fundos são imagens de exemplo.

## Módulos

| Pasta | O que gera |
|---|---|
| `relatorio_estatistico` | Relatório mensal em PDF e resumo em texto |
| `ppt_mensal` | Apresentação mensal em PowerPoint |
| `elucidacao` | Planilha da taxa de elucidação, a partir de um arquivo Access |
| `diaria` | PDF diário e aviso por WhatsApp |
| `quinzenal_final` | PDF quinzenal e aviso por WhatsApp |

## Uso

```bash
pip install -r requirements.txt
cp .env.example .env   # preencha com os seus dados
```

Menu com os três primeiros módulos, a partir da raiz:

```bash
python main.py
```

Os outros dois rodam dentro da própria pasta:

```bash
cd diaria && python app.py
cd quinzenal_final && python app.py   # só gera nos dias 1 e 16
```

## Requisitos

- Chrome ou Chromium, usado pelo `html2image` para transformar tabelas em imagem.
- Driver ODBC do Microsoft Access, só para `elucidacao`.
- Dentro de `DIR_SAIDA`, as pastas `diario`, `quinzenal`, `relatorios_estatisticos` e `APRESENTAÇÕES`.
- Caminhos relativos no `.env` valem a partir da pasta em que o comando é executado.
- Bancos e tabelas já criados; o repositório não inclui os scripts de criação.
