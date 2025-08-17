"""Answer model for storing AI-generated answers."""

from sqlalchemy import Column, Integer, Text, ForeignKey, Float
from sqlalchemy.orm import relationship

from app.db.base import Base


class Answer(Base):
    __tablename__ = "answers"

    id = Column(Integer, primary_key=True, index=True)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    answer_text = Column(Text, nullable=False)
    confidence_score = Column(Float)  # AI confidence in the answer
    generated_by = Column(Text)  # AI model used to generate answer

    # Relationships
    question = relationship("Question", back_populates="answers")