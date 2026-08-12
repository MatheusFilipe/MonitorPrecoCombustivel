from sqlalchemy import select

from monitor.models import GasStation


class GasStationAlreadyExistsError(Exception):
    pass


class GasStationNotFoundError(Exception):
    pass


def register_gas_station(session, name, address):
    if session.scalar(
        select(GasStation).where(
            (GasStation.name == name) | (GasStation.address == address)
        )
    ):
        raise GasStationAlreadyExistsError('Posto já cadastrado.')

    gs = GasStation(name=name, address=address)

    session.add(gs)
    session.commit()
    session.refresh(gs)

    return gs


def list_gas_stations(session):
    gs = session.scalars(select(GasStation)).all()

    return gs


def update_gas_station(session, id, name, address):
    gs = session.scalar(select(GasStation).where(GasStation.id == id))

    if not gs:
        raise GasStationNotFoundError('Posto não encontrado.')

    gs.name = name
    gs.address = address
    session.add(gs)
    session.commit()
    session.refresh(gs)

    return gs


def delete_gas_station(session, id):
    gs = session.scalar(select(GasStation).where(GasStation.id == id))

    if not gs:
        raise GasStationNotFoundError('Posto não encontrado.')

    session.delete(gs)
    session.commit()

    return 'Posto deletado com sucesso.'
