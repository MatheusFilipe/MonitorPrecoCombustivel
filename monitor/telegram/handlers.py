from telebot import types

from monitor.bot_launcher import bot
from monitor.database import get_session
from monitor.models import FuelType
from monitor.services.fuel_registration_service import register_fuel
from monitor.services.gas_station_service import list_gas_stations
from monitor.telegram.forms_model import FuelRegistration

fuel_data = {}
fuel_registrations = {}
gas_stations = set()
fuels = set()


@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.InlineKeyboardMarkup()

    register_fuel = types.InlineKeyboardButton(
        'Registrar Combustível', callback_data='register_fuel'
    )

    markup.add(register_fuel)

    text = f"""
    👋 Olá, {message.from_user.first_name}!
    O que você deseja fazer?
    """
    bot.send_message(message.chat.id, text, reply_markup=markup)


@bot.callback_query_handler()
def choose_action(call):
    match call.data:
        case 'register_fuel':
            choose_gas_station(call.message)

        case 'confirm_fuel_registration':
            try:
                fuel_registrations[fuel_data[call.message.chat.id].gas_station]
            except KeyError:
                fuel_registrations[
                    fuel_data[call.message.chat.id].gas_station
                ] = []
            fuel_registrations[
                fuel_data[call.message.chat.id].gas_station
            ].append({
                fuel_data[call.message.chat.id].fuel: fuel_data[
                    call.message.chat.id
                ].price
            })
            choose_another_fuel(call.message)

        case 'cancel_fuel_registration':
            fuel_data.clear()
            bot.send_message(call.message.chat.id, 'Registro cancelado.')

            choose_another_fuel(call.message)

        case 'choose_another_fuel':
            _select_fuel(call.message)

        case 'register_fuel_database':
            register_fuel_database(call.message)


def choose_gas_station(message):
    markup = types.ReplyKeyboardMarkup()

    with get_session() as session:
        for gs in list_gas_stations(session):
            gas_stations.add(gs.name)
            markup.add(types.KeyboardButton(gs.name))

    msg = bot.send_message(
        message.chat.id,
        'Selecione o posto de combustível:',
        reply_markup=markup,
    )
    bot.register_next_step_handler(msg, select_fuel)


def _select_fuel(message):
    markup = types.ReplyKeyboardMarkup()

    for fuel in FuelType:
        fuels.add(fuel.value)
        markup.add(types.KeyboardButton(fuel.value))

    msg = bot.send_message(
        message.chat.id, 'Selecione o combustível:', reply_markup=markup
    )
    bot.register_next_step_handler(msg, register_price)


def select_fuel(message):
    if message.text not in gas_stations:
        bot.send_message(
            message.chat.id, 'Por favor, selecione um posto válido!'
        )
        choose_gas_station(message)

    else:
        fuel_data[message.chat.id] = FuelRegistration(gas_station=message.text)
        _select_fuel(message)


def _register_price(message):
    msg = bot.send_message(
        message.chat.id,
        """Qual o valor do combustível selecionado?
        Escreva seguindo o formato do exemplo: 5.49""",
    )
    bot.register_next_step_handler(msg, confirm_fuel_registration)


def register_price(message):
    if message.text not in fuels:
        bot.send_message(
            message.chat.id, 'Por favor, selecione um combustível válido!'
        )
        _select_fuel(message)

    else:
        fuel_data[message.chat.id].fuel = message.text.lower()
        _register_price(message)


def confirm_fuel_registration(message):
    try:
        fuel_data[message.chat.id].price = float(message.text)

    except ValueError:
        bot.send_message(
            message.chat.id, 'Por favor, insira o valor no formato exigido!'
        )
        _register_price(message)

    else:
        text = (
            f'{fuel_data[message.chat.id].gas_station}: '
            f'{fuel_data[message.chat.id].fuel} '
            f'a R${fuel_data[message.chat.id].price:.2f}\n'
            'Você confirma esse registro?'
        )

        markup = types.InlineKeyboardMarkup()
        markup.add(
            types.InlineKeyboardButton(
                'Confirmar', callback_data='confirm_fuel_registration'
            ),
            types.InlineKeyboardButton(
                'Cancelar', callback_data='cancel_fuel_registration'
            ),
        )

        bot.send_message(message.chat.id, text, reply_markup=markup)


def choose_another_fuel(message):
    markup = types.InlineKeyboardMarkup()

    markup.add(
        types.InlineKeyboardButton('Sim', callback_data='choose_another_fuel'),
        types.InlineKeyboardButton(
            'Não', callback_data='register_fuel_database'
        ),
    )

    bot.send_message(
        message.chat.id,
        'Deseja registrar outro combustível desse mesmo posto?',
        reply_markup=markup,
    )


def register_fuel_database(message):
    if fuel_registrations == {}:
        bot.send_message(
            message.chat.id, 'Nenhum registro foi criado.'
        )

    else:
        gas_station = next(iter(fuel_registrations))
        fuels_prices = []
        for reg in fuel_registrations[gas_station]:
            for fuel, price in reg.items():
                fuels_prices.append({'fuel': fuel, 'price': price})

        with get_session() as session:
            register_fuel(session, gas_station, fuels_prices)

        bot.send_message(message.chat.id, 'Registro criado com sucesso!')

        fuel_data.clear()
        fuel_registrations.clear()
