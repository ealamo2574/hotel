class RoomNotAvailableError(Exception):
    pass

class UnderAgePersonError(Exception):
    pass

class OverCapacityError(Exception):
    pass

class InvalidDatesError(Exception):
    pass

class ReservationNotFoundError(Exception):
    pass

class ReservationAlreadyCancelledError(Exception):
    pass

class InvalidReservationStateError(Exception):
    pass