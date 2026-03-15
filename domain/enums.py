from enum import Enum

class UserRole(str, Enum):
    USER = "user"
    ADMIN = "admin"

class DepName(str, Enum):
    UOW = "uow"
    JWT = "jwt"

class UsecaseEntity(str, Enum):
    REGISTRATION = "registration"

class TaskStatus(str, Enum):
    PENDING = "pending"
    IN_PROCESS = "in_process"
    DONE = "done"
    FAILED = "failed"

class TaskKind(str, Enum):
    CREATE_TELEGRAM_NOTIFICATOR = "create_telegram_notificator"
    PROCESS_WEBHOOK = "process_webhook"

class NotificatorKind(str, Enum):
    TELEGRAM = "telegram"

class TelegramOperation(str, Enum):
    PING = "ping"
    SEND_MESSAGE = "send_message"
    GET_UPDATES = "get_updates"