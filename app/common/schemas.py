from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    """从字典或对象属性读取字段并校验。"""

    model_config = ConfigDict(from_attributes=True)


T = TypeVar("T")


class PageResult(BaseSchema, Generic[T]):
    """通用分页结果。"""

    items: list[T]
    page: int
    page_size: int
    total: int
