import pytest
from src.app import add_water, set_goal, reset_progress, calcular_meta_ideal

def test_add_water():
    # Testa se adicionar água incrementa o valor consumido corretamente
    result = add_water(500)
    assert result["consumed"] >= 500

def test_invalid_water():
    # Testa se o sistema barra volumes negativos ou zerados
    with pytest.raises(ValueError):
        add_water(-100)
    with pytest.raises(ValueError):
        add_water(0)

def test_set_goal():
    # Testa se a definição de uma nova meta funciona
    result = set_goal(3000)
    assert result["goal"] == 3000

def test_invalid_goal():
    # Testa se o sistema barra metas inválidas
    with pytest.raises(ValueError):
        set_goal(-500)
    with pytest.raises(ValueError):
        set_goal(0)

def test_reset_progress():
    # Funcionalidade do Colega: Testa se o reset joga o consumo de volta para zero
    add_water(500)  # Garante que há algum consumo registrado antes
    result = reset_progress()
    assert result["consumed"] == 0

def test_exibir_status_banco(capsys):
    # Testa se a interface de status imprime o cabeçalho esperado na tela
    from src.app import exibir_status_banco
    exibir_status_banco()
    captured = capsys.readouterr()
    assert "Status" in captured.out

def test_calcular_meta_ideal_sucesso():
    # Testa se um peso de 70kg retorna corretamente 2450ml (70 * 35)
    assert calcular_meta_ideal(70.0) == 2450

def test_calcular_meta_ideal_erro_peso_invalido():
    # Garante que pesos menores ou iguais a zero disparam erro
    with pytest.raises(ValueError):
        calcular_meta_ideal(-5)