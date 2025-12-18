import dns.resolver
import httpx
import asyncio
from cache_manager import cache_duo

async def executar_probe_assincrono(hostname: str):
    """Executa verificações de rede. O probe bloqueia mesmo se a whitelist permitir[cite: 35]."""
    try:
        # Probe de DNS
        dns.resolver.resolve(hostname, 'A')
        
        # Probe HTTP
        async with httpx.AsyncClient(timeout=2.0) as client:
            response = await client.get(f"http://{hostname}")
            if response.status_code >= 400:
                status_final = "bloqueado_pelo_probe_http"
            else:
                status_final = "aprovado"
    except Exception:
        status_final = "bloqueado_pelo_probe_falha_tecnica"

    # Atualiza o Cache Duo e Histórico [cite: 47, 48]
    cache_duo.atualizar(hostname, status_final)
    print(f"Resultado final para {hostname}: {status_final}")