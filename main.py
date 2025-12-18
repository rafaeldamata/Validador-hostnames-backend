from fastapi import FastAPI, BackgroundTasks
from engine import engine  # O arquivo que você já criou
from cache_manager import cache_duo
from workers import executar_probe_assincrono

app = FastAPI(title="API de Validação de Hostnames")

# Simulação: Carregar 1M de entradas na whitelist [cite: 5, 24]
engine.carregar_whitelist(["google.com", "github.com", "portal.interno"])

@app.post("/api/v1/check") # Contrato Tema A [cite: 14, 15]
async def check_hostnames(hostnames: list[str], background_tasks: BackgroundTasks):
    respostas_imediatas = []

    for host in hostnames:
        # 1) Checar cache primeiro (L1/L2) [cite: 12, 44]
        cache_hit = cache_duo.obter(host)
        if cache_hit:
            respostas_imediatas.append({"hostname": host, "status": cache_hit})
            continue

        # 2) Checar whitelist [cite: 20]
        permitido_na_whitelist = engine.checar_permissao(host)

        if permitido_na_whitelist:
            # 3) Se permitido -> Agendar probe assíncrono [cite: 11, 21, 31]
            background_tasks.add_task(executar_probe_assincrono, host)
            status = "aguardando_probe"
        else:
            status = "bloqueado_pela_whitelist"

        respostas_imediatas.append({"hostname": host, "status": status})

    # Responde rápido ao front sem esperar o probe lento [cite: 30, 45, 51]
    return respostas_imediatas

@app.get("/api/v1/history") # Histórico [cite: 17]
async def get_history():
    # Retorna o estado atual do cache como histórico simplificado
    return cache_duo.cache