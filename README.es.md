<p align="center"><img src="assets/demo.gif" alt="Demo ARA 1058" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo ARA 1058" width="120"></p>

# ARA 1058 — Guardián del Reciclaje

**Contaminación y riesgo, lote a lote — antes de que alguien se lastime. Solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1058/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1058 protege las operaciones de reciclaje: para cada lote (plástico, vidrio, metal, papel, orgánico, electrónicos, textil, mixto) pondera contaminación, humedad, cortantes, contenido peligroso, tiempo de almacenamiento y calor — escalado por la sensibilidad del material — en una puntuación de riesgo 0–100, un nivel (bajo/moderado/alto/crítico) y acciones correctivas concretas: reclasificar, secar antes de enfardar, aislar cortantes, despachar con urgencia, ventilar el área o derivar el residuo peligroso al canal especializado.

- Panel de seguridad oscuro (acento naranja) con matriz de contaminación/riesgo por material
- Cola de acciones correctivas ordenada por riesgo, riesgo ponderado y totales
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1058](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1058 demo                 # --lang en|pt|es
./bin/ara1058 analyze exemplo/lotes.json
./bin/ara1058 grafico assets/grafico.svg
./bin/ara1058 serve                # http://127.0.0.1:10580
make check
```

## Demo determinista

```text
ARA 1058 — Guardián del Reciclaje (2026-12-17)
- E-waste E5         electrónicos  52.9 moderado  derivar al canal especializado de peligrosos; aislar cortantes, contenedor rígido + EPP; ...
- Food organics O4   orgánico      30.7 moderado  reclasificar antes de procesar; secar antes de enfardar; ventilar y sombrear el área
Riesgo ponderado: 20.9 · Total en kg: 2700.0 · Peor lote: E-waste E5
```

## Ejemplo de entrada

Ver [`exemplo/lotes.json`](exemplo/lotes.json) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Cada lote: `name`, `material`, `kg`, `contamination_pct`, `moisture_pct`, `sharps`, `hazardous`, `storage_days`, `temperature_c`.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1058","porta":10580}` |
| GET | `/api/demo` | lotes de la demo determinista, puntuados |
| POST | `/api/analyze` | puntúa `{"batches":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Se ejecuta solo en `127.0.0.1:10580`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Es un apoyo de seguridad con pesos ilustrativos, no una evaluación certificada. **No** sustituye a un profesional de seguridad cualificado ni al organismo oficial de medio ambiente/salud, y el residuo peligroso siempre exige un canal especializado y EPP adecuado: ante la duda, detente y escala.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
