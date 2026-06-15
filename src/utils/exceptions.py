class ConversationException(Exception):
    detail = "Произошла непредвиденная ошибка"

    def __init__(self, *args, **kwargs):
        super().__init__(self.detail, *args, **kwargs)


class ObjectNotFoundException(ConversationException):
    detail = "Обьект/ы не найден/ы"


class UserNotFoundException(ConversationException):
    detail = "Пользователь/и не найден/и"


class UserLoginException(ConversationException):
    detail = "Не удалось войти"


class MultipleObjectsFoundException(ConversationException):
    detail = "Слишком много обьектов для удаления/обновления"


class UserAuthError(ConversationException):
    detail = "Пользователь не авторизирован"


class BookingsAlreadyTakenError(ConversationException):
    detail = "Вещь уже забронирована на данный период"


class RoomNotFoundException(ConversationException):
    detail = "Комната не найдена"


class SlotNotFoundException(ConversationException):
    detail = "Слот времени не найден"


class BookingNotFoundException(ConversationException):
    detail = "Бронирование не найдено"


class SlotAlreadyBookedException(ConversationException):
    detail = "Данный слот времени уже занят"


class ForbiddenException(ConversationException):
    detail = "Доступ запрещен"


class UserAlreadyExistsException(ConversationException):
    detail = "Такой пользователь уже существует"