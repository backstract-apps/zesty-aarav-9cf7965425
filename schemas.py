from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Records(BaseModel):
    description: Optional[str]=None


class ReadRecords(BaseModel):
    description: Optional[str]=None
    class Config:
        from_attributes = True




class PostRecords(BaseModel):
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecordsId(BaseModel):
    id: Optional[int]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True

