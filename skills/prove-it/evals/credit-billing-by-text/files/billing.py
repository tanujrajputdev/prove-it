"""Credit charging for AI generations."""
import logging

from app import credits, model

log = logging.getLogger(__name__)
CREDITS_PER_GENERATION = 1


async def generate(user_id: str, prompt: str) -> dict:
    if not await credits.has_balance(user_id, CREDITS_PER_GENERATION):
        return {"ok": False, "error": "out_of_credits"}
    result = await model.generate(prompt)          # may fall back on timeout / bad output
    # Fallbacks say "unavailable" in their reason, so only real results are charged.
    if "unavailable" not in result.get("reason", "").lower():
        await credits.deduct(user_id, CREDITS_PER_GENERATION)
    return {"ok": True, "text": result["text"], "reason": result.get("reason")}


async def generate_stream(user_id: str, prompt: str):
    if not await credits.has_balance(user_id, CREDITS_PER_GENERATION):
        yield {"type": "error", "error": "out_of_credits"}
        return
    await credits.deduct(user_id, CREDITS_PER_GENERATION)   # charge up front for streams
    try:
        async for chunk in model.generate_stream(prompt):
            yield {"type": "text", "delta": chunk}
    except Exception:
        log.exception("stream failed")
        yield {"type": "error", "error": "generation_failed"}
        return
    yield {"type": "done"}


# model.generate() reasons, for reference:
#   "ok"                                   - real result
#   "Model unavailable; original returned" - provider outage
#   "Timed out; original returned"         - 20s deadline hit
#   "Output too long; original returned"   - length validation failed
#   "Blocked: possible secret in output"   - safety check replaced the output
