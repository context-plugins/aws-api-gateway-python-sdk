from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .patch_operation import PatchOperation, PatchOperationDict


class RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd(SdkBaseModel):
    patch_operations: Optional[list[PatchOperation]] = Field(default=UNSET, alias="patchOperations")
    """For more information about supported patch operations, see Patch Operations."""


class RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict(TypedDict):
    patch_operations: NotRequired[list[PatchOperationDict]]
