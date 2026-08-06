import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from monitor.models import FuelType, table_registry
from monitor.services.fuel_registration_service import register_fuel
from monitor.services.gas_station_service import register_gas_station


@pytest.fixture
def session():
    engine = create_engine('sqlite:///:memory:')
    table_registry.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    table_registry.metadata.drop_all(engine)
    engine.dispose()


@pytest.fixture
def gas_station(session):
    return register_gas_station(session, 'Posto Teste', 'Rua dos Bobos, n° 0')


@pytest.fixture
def fuel_registration(session, gas_station):
    return register_fuel(
        session,
        gas_station.id,
        [
            {'fuel': FuelType.gasolina, 'price': 6.5},
            {'fuel': FuelType.etanol, 'price': 5},
        ],
    )
