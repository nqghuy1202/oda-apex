from pydantic import BaseModel


class ActionButton(BaseModel):
    label: str
    apex_url: str


class SuggestedQuestion(BaseModel):
    id: str
    text: str


class QueryRequest(BaseModel):
    question_id: str
    question_text: str
    module: str
    apex_user: str


class QueryResponse(BaseModel):
    answer_html: str
    action_buttons: list[ActionButton]
    suggested_questions: list[SuggestedQuestion]
    fallback_to_ticket: bool
    source_docs: list[str]


class IngestRequest(BaseModel):
    module: str
    file_name: str
    content: str


class QuestionItem(BaseModel):
    id: str
    text: str


class HistoryItem(BaseModel):
    question_text: str
    answer_html: str
    created_at: str
