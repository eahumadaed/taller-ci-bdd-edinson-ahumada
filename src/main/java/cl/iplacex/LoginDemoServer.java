package cl.iplacex;

import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;

import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;

public class LoginDemoServer {
    private static final AuthService AUTH_SERVICE = new AuthService();

    public static void main(String[] args) throws IOException {
        int port = Integer.parseInt(System.getProperty("port", "8080"));
        HttpServer server = HttpServer.create(new InetSocketAddress(port), 0);
        server.createContext("/health", LoginDemoServer::health);
        server.createContext("/login", LoginDemoServer::login);
        server.start();
        System.out.printf("LoginDemoServer iniciado en http://localhost:%d%n", port);
    }

    private static void health(HttpExchange exchange) throws IOException {
        respond(exchange, 200, "{\"status\":\"ok\"}");
    }

    private static void login(HttpExchange exchange) throws IOException {
        if (!"POST".equalsIgnoreCase(exchange.getRequestMethod())) {
            respond(exchange, 405, "{\"error\":\"Metodo no permitido\"}");
            return;
        }

        String body = new String(exchange.getRequestBody().readAllBytes(), StandardCharsets.UTF_8);
        Map<String, String> fields = parseJsonLikeBody(body);
        LoginResult result = AUTH_SERVICE.login(fields.get("username"), fields.get("password"));
        int status = result.allowed() ? 200 : 401;
        respond(exchange, status, "{\"allowed\":" + result.allowed() + ",\"message\":\"" + result.message() + "\"}");
    }

    private static Map<String, String> parseJsonLikeBody(String body) {
        Map<String, String> values = new HashMap<>();
        String sanitized = body.replace("{", "").replace("}", "").replace("\"", "");
        for (String pair : sanitized.split(",")) {
            String[] parts = pair.split(":", 2);
            if (parts.length == 2) {
                values.put(parts[0].trim(), parts[1].trim());
            }
        }
        return values;
    }

    private static void respond(HttpExchange exchange, int status, String body) throws IOException {
        byte[] payload = body.getBytes(StandardCharsets.UTF_8);
        exchange.getResponseHeaders().set("Content-Type", "application/json; charset=utf-8");
        exchange.sendResponseHeaders(status, payload.length);
        try (OutputStream output = exchange.getResponseBody()) {
            output.write(payload);
        }
    }
}
