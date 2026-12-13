from llm import review_chain, summary_chain

async def review(req: str):
    return await review_chain.ainvoke({"text":req})

async def summary_stream(req: str):
    async for chunk in summary_chain.astream({"text": req}):
        yield chunk