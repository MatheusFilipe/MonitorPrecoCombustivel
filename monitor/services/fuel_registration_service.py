from sqlalchemy import select

from monitor.models import FuelPrice, FuelRegistration


def register_fuel(session, gs_id, fuels_prices):
    reg = FuelRegistration(gs_id=gs_id)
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
