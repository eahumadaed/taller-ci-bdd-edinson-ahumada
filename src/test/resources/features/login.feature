# language: es
Característica: Inicio de sesion
  Como integrante del equipo de calidad
  Quiero validar el flujo de login
  Para asegurar que solo usuarios autorizados accedan al sistema

  Escenario: Login exitoso con credenciales validas
    Dado que existe un usuario registrado "edinson" con clave "ClaveSegura123"
    Cuando intenta iniciar sesion con usuario "edinson" y clave "ClaveSegura123"
    Entonces el acceso debe ser permitido
    Y el mensaje debe ser "Acceso concedido"

  Esquema del escenario: Validacion de intentos de login
    Dado que existe un usuario registrado "qa_user" con clave "Testing2026"
    Cuando intenta iniciar sesion con usuario "<usuario>" y clave "<clave>"
    Entonces el acceso debe ser "<resultado>"
    Y el mensaje debe ser "<mensaje>"

    Ejemplos:
      | usuario | clave       | resultado | mensaje                 |
      | qa_user | Testing2026 | permitido | Acceso concedido        |
      | qa_user | incorrecta  | denegado  | Credenciales invalidas  |
      |         | Testing2026 | denegado  | Usuario y clave son obligatorios |
