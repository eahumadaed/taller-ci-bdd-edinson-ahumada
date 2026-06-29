package cl.iplacex.bdd;

import cl.iplacex.AuthService;
import cl.iplacex.LoginResult;
import io.cucumber.java.es.Cuando;
import io.cucumber.java.es.Dado;
import io.cucumber.java.es.Entonces;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

public class LoginSteps {
    private AuthService authService;
    private LoginResult result;

    @Dado("que existe un usuario registrado {string} con clave {string}")
    public void existeUnUsuarioRegistrado(String username, String password) {
        authService = new AuthService(java.util.Map.of(username, password));
    }

    @Cuando("intenta iniciar sesion con usuario {string} y clave {string}")
    public void intentaIniciarSesion(String username, String password) {
        result = authService.login(username, password);
    }

    @Entonces("el acceso debe ser permitido")
    public void accesoPermitido() {
        assertTrue(result.allowed(), "Se esperaba acceso permitido");
    }

    @Entonces("el mensaje debe ser {string}")
    public void mensajeEsperado(String message) {
        assertEquals(message, result.message());
    }

    @Entonces("el acceso debe ser {string}")
    public void accesoDebeSer(String expectedAccess) {
        boolean expected = "permitido".equalsIgnoreCase(expectedAccess);
        assertEquals(expected, result.allowed());
    }
}
