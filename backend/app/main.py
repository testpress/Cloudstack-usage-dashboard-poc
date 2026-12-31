from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from .cloudstack_client import CloudStackClient

app = FastAPI(title="CloudStack Usage PoC")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)


def client() -> CloudStackClient:
    return CloudStackClient()


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/summary")
def summary() -> dict:
    return client().get_summary()


@app.get("/api/domains")
def domains() -> dict:
    return {"domains": client().list_domains()}


@app.get("/api/domains/{domain_id}")
def domain_details(
    domain_id: str,
    startdate: str | None = Query(default=None),
    enddate: str | None = Query(default=None),
) -> dict:
    try:
        return client().get_domain_details(domain_id, startdate, enddate)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/vms")
def vms() -> dict:
    return {"vms": client().list_vms()}


@app.get("/api/vms/{vm_id}")
def vm_details(vm_id: str) -> dict:
    return client().get_vm_details(vm_id)
