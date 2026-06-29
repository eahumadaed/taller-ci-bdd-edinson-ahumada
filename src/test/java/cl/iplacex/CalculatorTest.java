package cl.iplacex;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;

class CalculatorTest {
    private final Calculator calculator = new Calculator();

    @Test
    @DisplayName("sumar retorna la suma exacta de dos numeros")
    void sumarRetornaResultadoCorrecto() {
        assertEquals(8, calculator.sumar(5, 3));
    }

    @Test
    @DisplayName("restar retorna la diferencia exacta de dos numeros")
    void restarRetornaResultadoCorrecto() {
        assertEquals(2, calculator.restar(5, 3));
    }

    @Test
    @DisplayName("sumar soporta numeros negativos sin depender de otros tests")
    void sumarNumerosNegativos() {
        assertEquals(-7, calculator.sumar(-4, -3));
    }
}
