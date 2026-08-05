import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from monitor.models import GasStation, table_registry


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
    gs = GasStation(name='Posto Teste', address='Rua dos Bobos, n° 0')

    session.add(gs)
    session.commit()
    session.refresh(gs)

    return gs
