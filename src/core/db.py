# engine — это подключение к базе.
# session_factory — это фабрика, которая создаёт сессии.
# session — это конкретная рабочая сессия для одного запроса.
# dispose() — закрывает соединение с базой при выключении проекта.
# session_getter() — отдаёт сессию в FastAPI-роуты через Depends.
from .config import settings
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker


class DataBaseHelper:
    def __init__(
        self,
        url: str,                 # ссылка подключения к базе данных
        echo: bool = False,        # показывать ли SQL-запросы в консоли
        echo_pool: bool = False,   # показывать ли работу пула соединений
        pool_size: int = 5,        # сколько соединений с БД держать постоянно
        max_overflow: int = 10     # сколько дополнительных соединений можно создать
    ) -> None:
        # Создаём engine — это главный объект подключения к базе
        # Через него SQLAlchemy будет общаться с PostgreSQL
        self.engine = create_async_engine(
            url=url,
            echo=echo,
            echo_pool=echo_pool,
            max_overflow=max_overflow,
            pool_size=pool_size,
        )
        # Создаём фабрику сессий
        # Сессия нужна, чтобы делать запросы:
        # SELECT, INSERT, UPDATE, DELETE
        self.session_factory = async_sessionmaker(
            bind=self.engine,          # привязываем сессии к нашему engine
            autocommit=False,
            autoflush=False,
            expire_on_commit=False,    # после commit объекты не будут "очищаться"
        )
    # Этот метод вызывается при остановке приложения
    # Он закрывает соединения с базой
    async def dispose(self):
        await self.engine.dispose()

    # Этот метод будет отдавать сессию в роуты FastAPI
    async def session_getter(self):
        # Открываем новую сессию
        async with self.session_factory() as session:
            # отдаём эту сессию туда, где она нужна
            yield session
            # после завершения запроса сессия автоматически закроется


db_helper = DataBaseHelper(
    url=str(settings.db.url),
    echo=settings.db.echo,
    echo_pool=settings.db.echo_pool,
    max_overflow=settings.db.max_overflow,
    pool_size=settings.db.pool_size
)
