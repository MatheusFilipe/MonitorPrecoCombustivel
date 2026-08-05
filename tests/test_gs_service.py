import pytest

from monitor.services.gas_station_service import (
    GasStationAlreadyExistsError,
    GasStationNotFoundError,
    delete_gas_station,
    list_gas_stations,
    register_gas_station,
    update_gas_station,
)


def test_register_gas_station(session):
    gs = register_gas_station(session, 'Posto Teste', 'Rua dos Bobos, n° 0')

    assert (gs.id, gs.name, gs.address) == (
        1,
        'Posto Teste',
        'Rua dos Bobos, n° 0',
    )


def test_register_gas_station_conflict(session, gas_station):
    with pytest.raises(
        GasStationAlreadyExistsError, match='Posto já cadastrado.'
    ):
        register_gas_station(session, 'Posto Teste', 'Rua dos Bobos, n° 0')


def test_list_gas_stations(session, gas_station):
    gs = list_gas_stations(session)

    assert gs == [gas_station]


def test_list_gas_stations_empty(session):
    gs = list_gas_stations(session)

    assert gs == []


def test_update_gas_station(session, gas_station):
    gs = update_gas_station(
        session, gas_station.id, 'Posto Teste II', 'Rua dos Bobos, n° 1'
    )

    assert (gs.id, gs.name, gs.address) == (
        gas_station.id,
        'Posto Teste II',
        'Rua dos Bobos, n° 1',
    )


def test_update_gas_station_not_found(session):
    with pytest.raises(
        GasStationNotFoundError, match='Posto não encontrado.'
    ):
        update_gas_station(session, 67, 'Teste', 'Teste')


def test_delete_gas_station(session, gas_station):
    gs = delete_gas_station(session, gas_station.id)

    assert gs == 'Posto deletado com sucesso.'


def test_delete_gas_station_not_found(session):
    with pytest.raises(
        GasStationNotFoundError, match='Posto não encontrado.'
    ):
        delete_gas_station(session, 67)
