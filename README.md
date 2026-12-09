# Classification_basic_v1

## Checklist: ¿conviene usar AutoML (p. ej. GCP Vertex AI AutoML) para este problema?

Marca cada punto antes de decidir. Si varios "Sí conviene" quedan sin cumplir, primero resuelve eso o usa un modelo manual.

| # | Condición | Conviene AutoML si... | No conviene si... |
|---|-----------|-----------------------|-------------------|
| 1 | Tamaño de datos | Hay suficientes filas por clase (en GCP tabular, mínimo 1.000 filas; idealmente cientos por clase) y las columnas son tabulares | Pocas filas, clases con muy pocos ejemplos, o datos no tabulares que requieren otro servicio |
| 2 | Calidad de etiquetas | La variable objetivo está bien definida, es consistente y sin ruido relevante | Etiquetas ambiguas, subjetivas o con fuga (leakage) de información del futuro |
| 3 | Métrica definida | Existe una métrica de negocio acordada (accuracy, F1, AUC, costo del error) | No se sabe qué significa "buen modelo" |
| 4 | Baseline manual | Ya hay un baseline simple (p. ej. regresión logística, como en este notebook) contra el que comparar | No hay referencia: no se sabrá si AutoML aporta algo |
| 5 | Presupuesto de cómputo | Se acepta el costo por hora de entrenamiento y el tiempo de espera | Presupuesto ajustado o necesidad de iterar muchas veces rápido |
| 6 | Interpretabilidad | Basta con importancia de variables aproximada; se tolera una "caja negra" | Se exige explicar cada coeficiente/decisión (regulación, cliente que necesita entender el modelo) |
| 7 | Calidad de features | Los datos están limpios, sin nulos críticos y con tipos correctos (ver exploración del notebook) | Hace falta mucha ingeniería de variables de dominio que AutoML no puede inventar |
| 8 | Desbalance de clases | Clases razonablemente balanceadas o con estrategia clara | Desbalance fuerte sin plan (pesos, muestreo, métrica adecuada) |
| 9 | Despliegue y mantenimiento | Se necesita endpoint gestionado y reentrenamiento sencillo | Hay restricciones de privacidad/residencia de datos o de latencia/costo de inferencia |
| 10 | Capacidad del equipo | Poco tiempo o poco personal de ML | El equipo puede construir y mantener un modelo propio más barato |

Regla práctica: AutoML conviene cuando 1-6 están cubiertos y el baseline manual deja margen de mejora; si el baseline ya rinde bien (ver la comparación de modelos más abajo) AutoML probablemente no justifica su costo.

---

This exercise arises from the need to explain to a client what conditions a database must meet in order to be modeled in GCP autoML in a classification model.  It consists of 3 parts, the general exploration of the variables in shape conditions, the exploration in conditions of linear and / or non-linear correlation and the prediction with a classification model by LogisticRegression from sklearn. Although it is not my favorite classification technique, in this case it meets both the criteria of ease to explain to the client the business philosophy behind the process.


## Comparación con modelos de árboles

Script: `compare_models.py` (mismo preprocesado y split que el notebook: `StandardScaler`, `test_size=0.20`, `random_state=0`; 400 registros de test, 4 clases). Ejecutar: `nix develop . -c python compare_models.py`.

| Modelo | Accuracy | Precision (macro) | Recall (macro) | F1 (macro) |
|--------|----------|-------------------|----------------|------------|
| LogisticRegression (notebook) | 0.9550 | 0.9548 | 0.9533 | 0.9539 |
| RandomForest (300 árboles) | 0.8575 | 0.8531 | 0.8547 | 0.8536 |
| GradientBoosting (defaults) | 0.9125 | 0.9124 | 0.9112 | 0.9116 |

Hiperparámetros por defecto (sin tuning) y un solo split: la diferencia es indicativa, no concluyente. En este dataset la regresión logística supera a los árboles, lo que apoya la regla de la checklist: si un baseline simple ya rinde bien, AutoML probablemente no justifica su costo.
