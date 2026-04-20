from aiogram.fsm.state import State, StatesGroup


class NearbyState(StatesGroup):
    choosing_category = State()
    waiting_for_location = State()