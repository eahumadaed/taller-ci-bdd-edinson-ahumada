package cl.iplacex;

public record LoginResult(boolean allowed, String message) {
    public static LoginResult allowed(String message) {
        return new LoginResult(true, message);
    }

    public static LoginResult denied(String message) {
        return new LoginResult(false, message);
    }
}
