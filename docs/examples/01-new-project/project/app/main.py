from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, RedirectResponse
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from app.codes import new_code
from app.db import get_session, init_db
from app.models import Link, LinkCreate, LinkOut

MAX_CODE_ATTEMPTS = 5
SessionDep = Annotated[Session, Depends(get_session)]


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(title="shortlink", lifespan=lifespan)


def error(status: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=status, content={"error": {"code": code, "message": message}})


@app.exception_handler(RequestValidationError)
async def invalid_request(_: Request, exc: RequestValidationError) -> JSONResponse:
    first = exc.errors()[0] if exc.errors() else {}
    message = str(first.get("msg", "Invalid request.")).removeprefix("Value error, ")
    return error(422, "invalid_request", message)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/links", response_model=LinkOut, status_code=201)
def create_link(body: LinkCreate, response: Response, session: SessionDep) -> Link:
    existing = session.exec(select(Link).where(Link.url == body.url)).first()
    if existing:
        response.status_code = 200
        return existing
    for _ in range(MAX_CODE_ATTEMPTS):
        link = Link(code=new_code(), url=body.url)
        session.add(link)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            winner = session.exec(select(Link).where(Link.url == body.url)).first()
            if winner:  # a concurrent request stored the same URL first
                response.status_code = 200
                return winner
            continue  # code collision: try a fresh code
        session.refresh(link)
        return link
    raise RuntimeError("could not allocate a unique code")


@app.get("/links/{code}", response_model=LinkOut)
def link_stats(code: str, session: SessionDep):
    link = session.exec(select(Link).where(Link.code == code)).first()
    if not link:
        return error(404, "not_found", "No link with that code.")
    return link


@app.get("/{code}")
def follow(code: str, session: SessionDep):
    link = session.exec(select(Link).where(Link.code == code)).first()
    if not link:
        return error(404, "not_found", "No link with that code.")
    link.clicks += 1
    session.add(link)
    session.commit()
    return RedirectResponse(link.url, status_code=307)
