# Repositorio de Programación

**Alumno:** Juan Loreto (`veve69-ostiatio`) · **Ciclo:** 1.º DAW · **Módulo:** Programación / Entornos de Desarrollo (`UT03_AP1.2`)

Repositorio de ejercicios en Python y prácticas de control de versiones colaborativo con Git y GitHub (gestión de *issues*, ramas, revisiones cruzadas y *pull requests*).

## Estructura del proyecto

* `src/programacion/`: ejercicios y scripts de clase (incluye `UT01_A10.py`, con comprobación de años bisiestos)
* `README.md`: documentación general del repositorio

## Flujo de trabajo colaborativo

1. **Clonado y ramas:** trabajar siempre en una rama nueva (`git switch -c <rama>`) sin modificar `main` directamente.
2. **Commits y subida:** registrar los cambios con `git add` y `git commit`, y publicar la rama con `git push -u origin <rama>`.
3. **Pull Requests:** abrir la PR hacia `main`, asignar al revisor correspondiente (`Freneticc` en las revisiones cruzadas del repositorio de Jorge) e incluir `Closes #n` en la descripción para enlazar y cerrar automáticamente el *issue* al fusionar.

## Notas de colaboración

* Actualización reciente en `UT01_A10.py` mediante la rama `mejora-ut01-a10` para permitir introducir un año y determinar si es bisiesto.