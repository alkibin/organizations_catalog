from pydantic import Field
from pydantic_settings import BaseSettings
from pydantic_settings import SettingsConfigDict


class Settings(BaseSettings):
    project_name: str = 'Kareta mobile'
    timezone: int = 3

    db_host: str = Field(default='localhost', json_schema_extra={'env': 'DB_HOST'})
    db_port: int = Field(default=5432, json_schema_extra={'env': 'DB_PORT'})
    db_user: str = Field(default='prod_user', json_schema_extra={'env': 'DB_USER'})
    db_password: str = Field(default='prod_password', json_schema_extra={'env': 'DB_PASSWORD'})
    db_name: str = Field(default='db', json_schema_extra={'env': 'DB_NAME'})
    db_protocol: str = Field(default='postgresql+asyncpg', json_schema_extra={'env': 'DB_PROTOCOL'})

    app_env: str = Field(default='prod', json_schema_extra={'env': 'APP_ENV'})
    app_host: str = Field(default='0.0.0.0', json_schema_extra={'env': 'APP_HOST'})
    app_port: int = Field(default='8001', json_schema_extra={'env': 'APP_PORT'})

    access_secret_key: str = Field(
        default='secret',
        json_schema_extra={'env': 'ACCESS_SECRET_KEY'}
    )

    model_config = SettingsConfigDict(env_file=".dev.env")

    @property
    def DATABASE_URL(self):
        return f"{self.db_protocol}://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"


def get_settings() -> Settings:
    """
    Функция для загрузки данных Settings
    """

    return Settings()


settings = get_settings()
