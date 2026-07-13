import os
from pathlib import Path

from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import PostgresDsn

class RunConfig(BaseModel):
    host: str= "0.0.0.0"
    port: int= 8080

class DataBaseConfig(BaseModel):
    url: PostgresDsn
    echo: bool = False
    echo_pool: bool = False
    max_overflow: int = 50
    pool_size: int = 10

class JWTConfig(BaseModel):
    private_key_path: Path = Path(
        os.path.join(os.path.dirname(__file__), "..", "..", "..", ".jwt-private.pem")
    )
    public_key_path: Path = Path(
        os.path.join(os.path.dirname(__file__), "..", "..", "..", ".jwt-public.pem")
    )

    algorithm: str = 'RS256'
    access_token_expires_minutes: int = 15

path_env = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", ".env")
)
class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=path_env,
        case_sensitive=False,
        env_nested_delimiter="__",
        env_prefix="APP_CONFIG__"
    )
    run: RunConfig = RunConfig()
    db: DataBaseConfig
    jwt: JWTConfig = JWTConfig()

settings = Settings()