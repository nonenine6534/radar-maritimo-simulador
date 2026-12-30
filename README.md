# Radar marítimo simulado

Simula un barrido radar con blancos, distancia y demora. Proyecto educativo de práctica de Carlos Destrades (nonenine6534), con datos ficticios y sin datos reales.

## Problema que resuelve

Un blanco en pantalla solo sirve si sabes **a qué distancia está y en qué demora** (0° = norte, 90° = este). Este simulador calcula ambas desde coordenadas x/y en millas náuticas, filtra por alcance y por sector de barrido, y clasifica cada blanco (alerta / vigilar / lejano) para atender primero el más cercano.

## Cómo ejecutarlo

```bash
python3 main.py
python3 test_main.py
```

Sin dependencias externas (solo biblioteca estándar de Python).

## Ejemplo

```text
Barrido completo, alcance 12 millas (ordenado por distancia):
- Buque Bravo: 1.41 millas, demora 315°, alerta
- Buque Alfa: 5.00 millas, demora 37°, vigilar
- Buque Charlie: 10.20 millas, demora 101°, lejano
```

El cuarto blanco de la demo (20, 20) queda fuera del alcance de 12 millas y no aparece: el filtro de alcance es parte del modelo, no un adorno.

## Mejora del 2026-12-30

- Blancos con coordenadas reales del modelo (x este, y norte), distancia euclídea y demora verdadera con `atan2`.
- Barrido por alcance y por sector (centro y ancho), ordenado por distancia, con nivel de atención por cercanía.
- `test_main.py` con 3 pruebas: distancia/demora en los puntos cardinales, niveles y alcance, sector y orden.
