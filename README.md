# Proyecto Integrado — Lenguajes Interpretados (202037696)

Repositorio de consolidación y normalización de módulos desarrollados durante el periodo académico bajo el enfoque de **Aprendizaje Basado en Retos (ABR)** y el estándar de estilo **PEP 8** (4 espacios de indentación, nomenclatura `snake_case` y líneas de máximo 79 caracteres)[cite: 19, 21, 23].

**Autor:** Daniel García Galeano  
**Curso:** Lenguajes Interpretados — Código `202037696` (UNAD - ECBTI)[cite: 17, 19]

---

## Propósito del repositorio

Integrar en un espacio versionado y trazable los scripts desarrollados en las actividades previas del curso, aplicando refactorización, control de seguridad y optimización algorítmica para aplicaciones orientadas a supervisión y control de procesos industriales[cite: 19, 21, 22, 23].

---

## Módulos integrados

1. **Dosificación de Presión en Red de Gas Natural (`Presion red de gas natural.py`)**[cite: 26, 33]
   * Simula ciclos de control de presión asociados al transductor `XMLP010BC71F`, evaluando rangos operativos, acciones de inyección/estabilización/purga y condiciones críticas de seguridad[cite: 26].

2. **Consulta Segura de Registros Modbus (`tarea 3 medidor TUF-2000M.py`)**[cite: 28, 33]
   * Implementa un diccionario anidado que modela registros del caudalímetro ultrasónico `TUF-2000M` (`0x01` caudal instantáneo, `0x03` velocidad del fluido y `0x09` totalizador positivo) con acceso seguro mediante `.get()` y límite de intentos[cite: 28, 30, 33].

3. **Filtrado de Ruido Térmico en Calderas (`Tarea 4 Modulo filtrado calderas.py`)**[cite: 12, 33]
   * Calcula el promedio móvil acumulado de lecturas térmicas (transductor `RTD PT100`) mediante suma acumulativa en complejidad lineal $O(N)$, optimizando el rendimiento frente al enfoque cuadrático $O(N^2)$[cite: 3, 6, 7, 12, 33].

---

## Estándares y trazabilidad

* **Estilo:** Cumplimiento de reglas PEP 8 (`snake_case`, sangría de 4 espacios y longitud de línea $\le$ 79 caracteres)[cite: 23].
