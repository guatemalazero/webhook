from application.interfaces.database.uow import UnitOfWorkInterface

class PrivateOfficeUsecase:

    async def __call__(
        self,
        uow: UnitOfWorkInterface,
        user_id: str
    ):
        user_data = await uow.user.get_user(user_id)

        return user_data