package cl.iplacex;

import java.util.Map;
import java.util.Objects;

public class AuthService {
    private final Map<String, String> users;

    public AuthService() {
        this(Map.of(
                "edinson", "ClaveSegura123",
                "qa_user", "Testing2026"
        ));
    }

    public AuthService(Map<String, String> users) {
        this.users = Map.copyOf(users);
    }

    public LoginResult login(String username, String password) {
        if (isBlank(username) || isBlank(password)) {
            return LoginResult.denied("Usuario y clave son obligatorios");
        }

        String expectedPassword = users.get(username);
        if (Objects.equals(expectedPassword, password)) {
            return LoginResult.allowed("Acceso concedido");
        }

        return LoginResult.denied("Credenciales invalidas");
    }

    private boolean isBlank(String value) {
        return value == null || value.trim().isEmpty();
    }
}
