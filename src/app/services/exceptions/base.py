class BaseServiceException(Exception):
    """Базовый класс исключений для сервисного слоя"""

    def __str__(self) -> str:
        return f"{self.__class__.__name__}: {self.args}"

    def log_error(self):
        """
        Метод для логирования

        """

        print(self.__str__())