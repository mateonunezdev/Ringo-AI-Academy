import uvicorn

from academy_api.settings import Settings


def main() -> None:
    settings = Settings()
    uvicorn.run(
        "academy_api.app:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=False,
    )


if __name__ == "__main__":
    main()
