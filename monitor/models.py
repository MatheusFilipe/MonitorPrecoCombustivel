from datetime import datetime

from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, registry, relationship

table_registry = registry()


@table_registry.mapped_as_dataclass
class FuelRegistration:
    __tablename__ = 'fuel_registration'
    
    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    gs_id: Mapped[int] = mapped_column(ForeignKey('gas_stations.id'))
    registration_time: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now()
    )

    gas_station: Mapped['GasStation'] = relationship(
        init=False,
        foreign_keys=[gs_id],
        back_populates='gas_station'
    )
    

@table_registry.mapped_as_dataclass
class GasStation:
    __tablename__ = 'gas_stations'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    address: Mapped[str]

    history: Mapped[list[FuelRegistration]] = relationship(
        init=False,
        foreign_keys=[FuelRegistration.id],
        back_populates='history'
    )
