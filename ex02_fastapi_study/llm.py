import os
from langchain_aws import ChatBedrockConverse
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from operator import itemgetter

def get_llm(max_token: int= 512, temperature: float = 0.3):
    return ChatBedrockConverse(
        model = os.getenv("BEDROCK_MODEL_ID", "global.amazon.nova-2-lite-v1:0"),
        region_name = "ap-northeast-2",
        max_tokens = max_token,
        temperature = temperature,
        credentials_profile_name="my-bedrock"
    )

llm = get_llm()

# --- prompt ---
sentiment_prompt = ChatPromptTemplate.from_messages([
    ("system", "다음 리뷰의 감정을 긍정/부정/중립 중 하나로만 답한다. 부연설명은 하지 않는다."),
    ("human", "배송이 빨라서 좋았어요"),
    ("ai", "긍정"),
    ("human", "{text}"),
])

sentiment_chain = sentiment_prompt | llm | StrOutputParser()

keyword_prompt = ChatPromptTemplate.from_messages([
    ("system", "다음 리뷰에서 핵심 키워드 3개만 쉼표로 답한다."),
    ("human", "배송이 정말 빠르고 포장도 꼼꼼했어요. 다만 가격이 조금 비싸네요."),
    ("ai", "배송, 포장, 가격"),
    ("human", "화면은 선명한데 배터리가 하루도 안 가서 아쉬워요."),
    ("ai", "화면, 배터리, 지속시간"),
    ("human", "맛은 훌륭하지만 양이 적고 매장이 좁아요."),
    ("ai", "맛, 양, 매장"),
    ("human", "{text}"),
])
keyword_chain = keyword_prompt | llm | StrOutputParser()

summary_prompt = ChatPromptTemplate.from_messages([
    ("system", "다음 리뷰를 한 줄로 요약한다."),
    ("human", "배송이 정말 빠르고 포장도 꼼꼼했어요. 다만 가격이 조금 비싸네요."),
    ("ai", "배송과 포장은 만족스럽지만 가격이 다소 비싸다."),
    ("human", "화면은 선명한데 배터리가 하루도 안 가서 아쉬워요."),
    ("ai", "화면은 선명하나 배터리 지속시간이 짧다."),
    ("human", "맛은 훌륭하지만 양이 적고 매장이 좁아요."),
    ("ai", "맛은 좋지만 양이 적고 매장이 협소하다."),
    ("human", "{text}"),
])
summary_chain = summary_prompt | llm | StrOutputParser()

review_chain = RunnableParallel(
    sentiment = sentiment_chain,
    summary = summary_chain,
    keyword = keyword_chain,
    original = itemgetter("text"),
)