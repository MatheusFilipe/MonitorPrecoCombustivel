from sqlalchemy import select

from monitor.models import FuelPrice, FuelRegistration, GasStation


def register_fuel(session, gs_name, fuels_prices):
    gs = session.scalar(select(GasStation).where(GasStation.name == gs_name))
    reg = FuelRegistration(gs_id=gs.id)
    session.add(reg)
    session.commit()
    session.refresh(reg)

    for r in fuels_prices:
        fuel_price = FuelPrice(
            registration_id=reg.id, fuel=r['fuel'], price=r['price']
        )
        session.add(fuel_price)
        session.commit()
        session.refresh(fuel_price)

    session.refresh(reg)

    return reg


def list_fuel_registrations(session):
    regs = session.scalars(select(FuelRegistration)).all()

    return regs
