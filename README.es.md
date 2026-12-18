<p align="center"><img src="assets/demo.gif" alt="ARA 2002 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2002 logo" width="120"></p>

# ARA 2002 — Laboratorio de Ruta de Robot Aspirador

**Patrones de cobertura, obstáculos y cálculo de batería para robots aspiradores: medido, no adivinado.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2002/actions/workflows/ci.yml/badge.svg)

## Qué hace

Desde área, habitaciones, obstáculos, ancho de limpieza, velocidad, batería y solapamiento estima longitud del recorrido, tiempo, cobertura real, recargas, giros y área perdida.

- Interfaz única: cobertura en espiral del suelo (dark premium dashboard, accent `#fbbf24`)
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interfaz

![ARA 2002](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3)

```bash
./bin/ara2002 demo
./bin/ara2002 route exemplo/entrada.json
./bin/ara2002 grafico assets/grafico.svg
./bin/ara2002 serve   # http://127.0.0.1:20020
make check
```

## Demo determinista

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

## Entrada de ejemplo

See [`exemplo/entrada.json`](exemplo/entrada.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara2002","porta":20020}` |
| GET | `/api/demo` | resultado de la demo determinista |
| POST | `/api/route` | ejecuta el análisis con tu JSON |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Se ejecuta solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con preferencia guardada en `localStorage`.

## Límites honestos

Un modelo geométrico, no un mapa de tu casa. Alfombras, cables, umbrales y mascotas lo cambian todo; sigue la guía de seguridad del fabricante.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
