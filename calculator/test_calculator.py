import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from calculator import add, divide, main, multiply, power, subtract


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(3, 5), 8)

    def test_subtract(self):
        self.assertEqual(subtract(3, 5), -2)

    def test_multiply(self):
        self.assertEqual(multiply(-3, 5), -15)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(7, 0), 0)

    def test_divide(self):
        self.assertEqual(divide(7, 2), 3.5)

    def test_divide_by_zero_raises_error(self):
        with self.assertRaises(ZeroDivisionError):
            divide(7, 0)

    def test_power_with_positive_exponent(self):
        self.assertEqual(power(2, 3), 8)

    def test_power_with_zero_exponent(self):
        self.assertEqual(power(5, 0), 1)

    def test_power_with_negative_exponent(self):
        self.assertEqual(power(2, -1), 0.5)


class TestCalculatorMenu(unittest.TestCase):
    def run_menu(self, inputs):
        output = StringIO()
        with patch("builtins.input", side_effect=inputs), redirect_stdout(output):
            main()
        return output.getvalue().splitlines()

    def test_menu_runs_each_operation_before_exit(self):
        output = self.run_menu([
            "1", "2.5", "3",
            "2", "3", "5",
            "3", "4", "2",
            "4", "7", "2",
            "5", "3", "3",
            "0",
        ])

        self.assertIn("Resultado = 5.5", output)
        self.assertIn("Resultado = -2.0", output)
        self.assertIn("Resultado = 8.0", output)
        self.assertIn("Resultado = 3.5", output)
        self.assertIn("Resultado = 27.0", output)

    def test_menu_recovers_from_invalid_input(self):
        output = self.run_menu(["9", "1", "texto", "1", "2", "3", "0"])

        self.assertIn("Opción inválida. Elige un número del 0 al 5.", output)
        self.assertIn("Ingresa números válidos. Usa un punto para los decimales.", output)
        self.assertIn("Resultado = 5.0", output)

    def test_menu_recovers_from_division_by_zero(self):
        output = self.run_menu(["4", "7", "0", "4", "7", "2", "0"])

        self.assertIn("No se puede dividir entre cero.", output)
        self.assertIn("Resultado = 3.5", output)

    def test_menu_recovers_from_power_errors(self):
        output = self.run_menu([
            "5", "0", "-1",
            "5", "10", "1000",
            "5", "2", "-1",
            "0",
        ])

        self.assertIn("No se puede elevar cero a un exponente negativo.", output)
        self.assertIn("El resultado es demasiado grande.", output)
        self.assertIn("Resultado = 0.5", output)


if __name__ == "__main__":
    unittest.main()
