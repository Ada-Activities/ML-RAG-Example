from typing import TypedDict

# Amazon BMKB response structures
class BMKBDocumentExcerpt(TypedDict):
    text: str

class BMKBResultItem(TypedDict):
    content: BMKBDocumentExcerpt

class BMKBQueryResponse(TypedDict):
    retrievalResults: list[BMKBResultItem]

# Bedrock Converse response structures
class BedrockMessageContent(TypedDict):
    text: str

class BedrockMessage(TypedDict):
    content: list[BedrockMessageContent]

class BedrockOutput(TypedDict):
    message: BedrockMessage

class BedrockConverseResponse(TypedDict):
    output: BedrockOutput
