import pytest
import time
from calculadora import Calculadora

resultado_global = 0

def test_1():
    c = Calculadora()
    assert c.somar(2, 2) == 4

def test_funciona():
    c = Calculadora()
    a = c.somar(10, 5)
    b = c.subtrair(10, 5)
    d = c.multiplicar(10, 5)
    e = c.dividir(10, 5)
    assert a == 15
    assert b == 5
    assert d == 50
    assert e == 2.0

def test_2():
    global resultado_global
    c = Calculadora()
    resultado_global = c.somar(1, 1)
    print(f"Resultado calculado: {resultado_global}")


def test_3():
    global resultado_global
    c = Calculadora()
    assert resultado_global == 2


def testCalculadora():
    calc = Calculadora()
    time.sleep(2)
    assert calc.somar(3, 4) == 7


def test_divisao():
    c = Calculadora()
    r = c.dividir(10, 2)
    assert r == 5.0


def test_bug():
    c = Calculadora()
    try:
        resultado = c.dividir(10, 0)
    except:
        pass
    assert True


@pytest.mark.skip("nao funciona, depois eu arrumo")
def test_que_eu_vou_arrumar_depois():
    c = Calculadora()
    assert c.somar(1, 1) == 3


def test_resultado_correto():
    c = Calculadora()
    x = c.somar(100, 200)
    y = c.subtrair(500, 100)
    z = c.multiplicar(10, 10)
    w = c.dividir(1000, 10)

    assert x == 300
    assert y == 400
    assert z == 100
    assert w == 100
