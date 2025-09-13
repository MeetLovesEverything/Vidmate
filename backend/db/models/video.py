from db.base import Base 
from sqlalchemy import Column, TEXT, Integer,ForeignKey, Enum
import enum

class VisibilityStatus(enum.Enum):
    PRIVATE = "PRIVATE"
    PUBLIC = "PUBLIC"
    UNLISTED = "UNLISTED"

class ProcessingStatus(enum.Enum):
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"

class Video(Base):
    __tablename__ = "videos"
    id = Column(Integer, primary_key=True)
    title = Column(TEXT)
    description = Column(TEXT)
    user_id = Column(TEXT, ForeignKey("users.cognito_sub"))
    video_s3_key = Column(TEXT)
    visibility = Column(Enum(VisibilityStatus),nullable=False,default=VisibilityStatus.PRIVATE)
    is_processing = Column(Enum(ProcessingStatus),nullable=False,default=ProcessingStatus.IN_PROGRESS)

    def to_dict(self):
        res = {}
        for c in self.__table__.columns:
            value = getattr(self, c.name)
            if isinstance(value, enum.Enum):
                value = value.value
            res[c.name]=value
        return res

    