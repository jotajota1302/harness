---
id: revision-compartida
name: "Revisión compartida de prueba"
description: "Para qué sirve este flujo, en una línea."
tags: []
version: 1
execution: staged
stages:
  - id: trabajo
    label: Trabajo
    checkpoint: none
---

# Playbook — Revisión compartida de prueba

Describe aquí el objetivo del flujo para el caso {{ case.key }}.

## Etapa: trabajo

[[PHASE:trabajo]] — describe la tarea de esta etapa.

{{ harness }}

Si algo falla de forma irrecuperable imprime [[ERROR]] <motivo>.

<!-- nota del equipo -->
