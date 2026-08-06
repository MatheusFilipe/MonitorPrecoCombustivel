from decimal import Decimal

from monitor.models import FuelType
from monitor.services.fuel_registration_service import (
    list_fuel_registrations,
    register_fuel,
)


def test_register_fuel(session, gas_station):
    reg = register_fuel(
        session,
        gas_station.id,
        [
            {'fuel': FuelType.gasolina, 'price': 6.5},
            {'fuel': FuelType.etanol, 'price': 5},
        ],
    )

    assert reg.gas_station.name == gas_station.name
    assert reg.fuels[0].fuel == FuelType.gasolina
    assert reg.fuels[0].price == Decimal('6.5000000000')
    assert reg.fuels[1].fuel == FuelType.etanol
    assert reg.fuels[1].price == Decimal('5.0000000000')


def test_list_fuel_registrations(session, fuel_registration):
    regs = list_fuel_registrations(session)

    assert regs == [fuel_registration]
