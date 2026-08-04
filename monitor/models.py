from datetime import datetime
from decimal import Decimal
from enum import Enum

from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, registry, relationship

table_registry = registry()


class FuelType(Enum):
    gasolina = 'Gasolina'
    etanol = 'Etanol'
    diesel = 'Diesel'


@table_registry.mapped_as_dataclass
class FuelRegistration:
    __tablename__ = 'fuel_registrations'
    
    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    gs_id: Mapped[int] = mapped_column(ForeignKey('gas_stations.id'))
    registration_time: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now()
    )

    gas_station: Mapped['GasStation'] = relationship(
        init=False,
        foreign_keys=[gs_id],
        back_populates='history'
    )
    fuels: Mapped[list['FuelPrice']] = relationship(
        init=False,
        back_populates='registration'
    )
    

@table_registry.mapped_as_dataclass
class GasStation:
    __tablename__ = 'gas_stations'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    address: Mapped[str]

    history: Mapped[list[FuelRegistration]] = relationship(
        init=False,
        back_populates='gas_station'
    )


@table_registry.mapped_as_dataclass
class FuelPrice:
    __tablename__ = 'fuel_prices'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    registration_id: Mapped[int] = mapped_column(ForeignKey('fuel_registrations.id'))
    fuel: Mapped[FuelType]
    price: Mapped[Decimal]

    registration: Mapped['FuelRegistration'] = relationship(
        init=False,
        back_populates='fuels'
    )
