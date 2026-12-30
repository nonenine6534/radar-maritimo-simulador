from main import Blanco, barrido, diferencia_angular


def test_distancia_y_demora():
    b = Blanco("X", 3, 4)
    assert b.distancia == 5.0
    assert round(b.demora) == 37  # atan2(3, 4)
    assert Blanco("N", 0, 5).demora == 0
    assert Blanco("E", 5, 0).demora == 90
    assert Blanco("S", 0, -5).demora == 180


def test_nivel_y_alcance():
    assert Blanco("A", 1, 0).nivel == "alerta"
    assert Blanco("B", 4, 0).nivel == "vigilar"
    assert Blanco("C", 9, 0).nivel == "lejano"
    lejos = Blanco("D", 20, 20)
    assert barrido([lejos], alcance=12) == []


def test_sector_y_orden():
    blancos = [Blanco("Este", 5, 0), Blanco("Norte", 0, 3), Blanco("Sur", 0, -4)]
    assert [b.nombre for b in barrido(blancos)] == ["Norte", "Sur", "Este"]
    assert [b.nombre for b in barrido(blancos, centro=0, ancho=60)] == ["Norte"]
    assert diferencia_angular(350, 10) == 20
    try:
        barrido(blancos, alcance=0)
        assert False
    except ValueError:
        pass


if __name__ == "__main__":
    test_distancia_y_demora()
    test_nivel_y_alcance()
    test_sector_y_orden()
    print("OK 3 pruebas")
