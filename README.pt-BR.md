<p align="center"><img src="assets/demo.gif" alt="Demo ARA 1058" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo ARA 1058" width="120"></p>

# ARA 1058 — Guardião de Reciclagem

**Contaminação e risco, lote a lote — antes que alguém se machuque. Só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1058/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1058 protege operações de reciclagem: para cada lote (plástico, vidro, metal, papel, orgânico, eletrônicos, têxtil, misto) ele pondera contaminação, umidade, cortantes, conteúdo perigoso, tempo de armazenamento e calor — escalado pela sensibilidade do material — num score de risco 0–100, um nível (baixo/moderado/alto/crítico) e ações corretivas concretas: retriar, secar antes de enfardar, isolar cortantes, despachar com urgência, ventilar a baia ou encaminhar resíduo perigoso ao canal especializado.

- Painel de segurança escuro (acento laranja) com matriz de contaminação/risco por material
- Fila de ações corretivas ordenada por risco, risco ponderado e totais
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1058](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1058 demo                 # --lang en|pt|es
./bin/ara1058 analyze exemplo/lotes.json
./bin/ara1058 grafico assets/grafico.svg
./bin/ara1058 serve                # http://127.0.0.1:10580
make check
```

## Demo determinística

```text
ARA 1058 — Guardião de Reciclagem (2026-12-17)
- E-waste E5         eletrônicos   52.9 moderado  encaminhar ao canal especializado de perigosos; isolar cortantes, recipiente rígido + EPI; ...
- Food organics O4   orgânico      30.7 moderado  retriar antes de processar; secar antes de enfardar; ventilar e sombrear a baia
Risco ponderado: 20.9 · Total em kg: 2700.0 · Pior lote: E-waste E5
```

## Exemplo de entrada

Veja [`exemplo/lotes.json`](exemplo/lotes.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Cada lote: `name`, `material`, `kg`, `contamination_pct`, `moisture_pct`, `sharps`, `hazardous`, `storage_days`, `temperature_c`.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1058","porta":10580}` |
| GET | `/api/demo` | lotes da demo determinística, pontuados |
| POST | `/api/analyze` | pontua `{"batches":[...]}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:10580`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

É um apoio de segurança com pesos ilustrativos, não uma avaliação certificada. **Não** substitui profissional de segurança qualificado nem o órgão oficial de meio ambiente/saúde, e resíduo perigoso sempre exige canal especializado e EPI adequado — na dúvida, pare e escale.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
