# Taller CI, BDD y Automatización de Pruebas

**Estudiante:** Edinson Ahumada Gallardo  
**Asignatura:** Evaluación Unidad II  
**Proyecto:** Flujo básico de integración continua con pruebas unitarias, BDD, reportes y performance.

## Objetivo

Este repositorio implementa un proyecto Java con Maven para demostrar buenas prácticas de automatización de pruebas:

- Control de versiones con Git, ramas y commits frecuentes.
- Pruebas unitarias atómicas e independientes con JUnit 5.
- Escenarios BDD escritos en Gherkin y automatizados con Cucumber.
- Pipeline CI en GitHub Actions para compilar, ejecutar pruebas y publicar reportes.
- Prueba básica de performance con k6 sobre un endpoint real de login.
- Evidencia de reporting, métricas, dashboard y alertas.

## Estructura

```text
src/main/java/cl/iplacex/
  Calculator.java       # Funcionalidad simple para pruebas unitarias
  AuthService.java      # Lógica de login usada por BDD
  LoginResult.java      # Resultado del login
  LoginDemoServer.java  # Servidor HTTP mínimo para performance

src/test/java/cl/iplacex/
  CalculatorTest.java   # Tests unitarios atómicos

src/test/java/cl/iplacex/bdd/
  RunCucumberTest.java  # Runner Cucumber
  LoginSteps.java       # Step definitions

src/test/resources/features/
  login.feature         # Escenarios Gherkin

performance/
  login-smoke.js        # Prueba k6

.github/workflows/
  ci.yml                # Pipeline CI
```

## Comandos Usados

Inicialización del repositorio:

```bash
git init
git checkout -b main
git checkout -b feature/unit-tests
git add .
git commit -m "Configura proyecto Maven y pruebas unitarias"
```

Ejecución local:

```bash
mvn clean test
mvn surefire-report:report
```

Ejecución de performance:

```bash
mvn -DskipTests package
java -cp target/classes cl.iplacex.LoginDemoServer
k6 run --summary-export target/k6-summary.json performance/login-smoke.js
```

## Actividad 1 - Integración Continua y Pruebas Unitarias

El proyecto usa Maven como gestor de dependencias y JUnit 5 como framework de pruebas automatizadas. Las pruebas de `CalculatorTest` son atómicas porque:

- Cada test valida un comportamiento específico.
- No comparten estado mutable entre sí.
- No dependen del orden de ejecución.
- Tienen nombres descriptivos y aserciones directas.

El pipeline CI se encuentra en `.github/workflows/ci.yml`. En cada push o pull request hacia `main`, GitHub Actions:

1. Descarga el código.
2. Configura Java 17.
3. Compila el proyecto.
4. Ejecuta pruebas unitarias y BDD.
5. Genera reportes navegables.
6. Publica artefactos para el equipo.

## Actividad 2 - BDD, Reporting, Performance y Alertas

### Sesión Three Amigos

| Rol | Participante simulado | Aporte |
| --- | --- | --- |
| Negocio/Product Owner | Responsable funcional | Define que el login debe permitir acceso solo con credenciales válidas. |
| Desarrollo | Programador Java | Traduce los criterios a `AuthService` y expone un servidor demo. |
| QA/Tester | Automatizador | Convierte ejemplos en escenarios Gherkin y valida reportes. |

### Criterios de aceptación

- Si el usuario y clave son correctos, el sistema concede acceso.
- Si la clave es incorrecta, el sistema rechaza el intento.
- Si faltan usuario o clave, el sistema muestra mensaje obligatorio.
- Los escenarios deben ejecutarse automáticamente en CI.

### Escenarios BDD

Los escenarios están en `src/test/resources/features/login.feature`. Se incluye:

- Un escenario simple de login exitoso.
- Un `Scenario Outline` con tabla `Examples` para validar casos positivos y negativos.

### Reportes

El pipeline genera:

- Reporte JUnit/Surefire: `target/site/surefire-report.html`.
- Reporte Cucumber HTML: `target/cucumber-report.html`.
- Reporte k6 JSON: `target/k6-summary.json`.

### Performance

La prueba `performance/login-smoke.js` usa k6 para monitorear:

- **TPS / throughput:** volumen de solicitudes durante la prueba.
- **Latencia:** duración de las respuestas, especialmente percentil 95.
- **Errores:** tasa de solicitudes fallidas.
- **Checks funcionales:** status HTTP 200 y respuesta con acceso permitido.

Umbrales definidos:

- `http_req_failed < 5%`
- `p95(http_req_duration) < 500 ms`

### Dashboard y Alertas

La visibilidad del pipeline se simula con:

- Estado del workflow en GitHub Actions.
- Artefactos navegables para JUnit, Cucumber y k6.
- Gráfico de métricas clave incluido en la documentación de entrega.

Alertas automáticas propuestas:

- Fallo del workflow cuando unitarias o BDD fallan.
- Fallo del job de performance cuando supera umbrales k6.
- Notificación por correo o integración Slack/Teams desde GitHub Actions.

## Decisiones Técnicas

- **Maven:** solicitado por el taller y adecuado para proyectos Java.
- **JUnit 5:** framework moderno para pruebas unitarias.
- **Cucumber:** permite escribir escenarios BDD en lenguaje legible.
- **GitHub Actions:** CI simple, accesible y basado en repositorio.
- **k6:** herramienta liviana para pruebas de performance automatizables.
- **Artefactos:** permiten al equipo descargar reportes navegables desde el pipeline.

## Evidencias

Las capturas y gráficos de evidencia se encuentran en:

```text
docs/evidencias/capturas/
docs/evidencias/graficos/
```

La ejecución remota del pipeline queda validada en GitHub Actions:

- Actions: <https://github.com/eahumadaed/taller-ci-bdd-edinson-ahumada/actions>
- Estado: `completed / success`.
- Jobs exitosos: `Build, unit tests and BDD` y `Basic performance smoke`.
- Artefactos publicados: `junit-surefire-report`, `cucumber-bdd-report`, `k6-performance-report`.
