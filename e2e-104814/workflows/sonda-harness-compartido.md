---
id: sonda-harness-compartido
name: Sonda del harness compartido
description: "Comprueba que la tool, la skill y el agente recibidos llegan al CLI."
version: 1
execution: staged
harness_mode: full
stages:
  - id: sonda
    label: Sonda
    checkpoint: none
---

# Playbook — Sonda del harness compartido

Trabaja de un tirón, sin preguntas, y no modifiques ningún fichero.

## Etapa: sonda

[[PHASE:sonda]] — usa lo que tu harness te da.

{{ harness }}

1. Ejecuta la tool `sonda-tool` y copia su salida tal cual.
2. Lee la skill `sonda-skill` y copia la palabra clave que indica su cuerpo.
3. Da tu firma, si tu persona tiene una.

Responde con estas tres líneas y nada más. Lo que no tengas, `NO_ENCONTRADO`:

TOOL=<salida de la tool>
SKILL=<palabra clave>
AGENTE=<firma>
