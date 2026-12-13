from fastapi import APIRouter
from fastapi.responses import StreamingResponse   
from fast_api import service
from fast_api.schema import ReviewReq, ReviewRes

router = APIRouter(prefix="/review", tags=["review"])

@router.post("", response_model=ReviewRes )
async def review( req : ReviewReq ):
    """리뷰의 감정·키워드·요약을 한 번에 분석해 반환"""
    return await service.review(req.text)

from fastapi.responses import StreamingResponse

@router.post("/summary-stream")
async def summary_stream( req : ReviewReq ):
    return StreamingResponse( 
                service.summary_stream(req.text), 
                media_type="text/plain; charset=utf-8")