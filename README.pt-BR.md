<p align="center"><img src="assets/demo.gif" alt="ARA 2002 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2002 logo" width="120"></p>

# ARA 2002 — Laboratório de Rota de Robô Aspirador

**Padrões de cobertura, obstáculos e conta de bateria para robôs aspiradores — medido, não chutado.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2002/actions/workflows/ci.yml/badge.svg)

## O que faz

A partir de área, cômodos, obstáculos, largura de limpeza, velocidade, bateria e sobreposição, estima comprimento do caminho, tempo, cobertura real, recargas, curvas e área perdida.

- Interface única: cobertura em espiral do piso (dark premium dashboard, accent `#fbbf24`)
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interface

![ARA 2002](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3)

```bash
./bin/ara2002 demo
./bin/ara2002 route exemplo/entrada.json
./bin/ara2002 grafico assets/grafico.svg
./bin/ara2002 serve   # http://127.0.0.1:20020
make check
```

## Demo determinística

```text
ARA 2002 — Robot Vacuum Route Lab (demo, 2026-12-18)
verdict: efficient
- path_m: 241.18 m
- minutes: 15.41 min
- coverage_pct: 90.10 %
- charges: 1.00
- turns: 127.00
- missed_m2: 8.42 m²
warnings: none
```

## Entrada de exemplo

See [`exemplo/entrada.json`](exemplo/entrada.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara2002","porta":20020}` |
| GET | `/api/demo` | resultado da demo determinística |
| POST | `/api/route` | executa a análise com seu JSON |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com preferência salva em `localStorage`.

## Limites honestos

Um modelo geométrico, não um mapa da sua casa. Tapetes, cabos, soleiras e pets mudam tudo; siga a orientação de segurança do fabricante.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
