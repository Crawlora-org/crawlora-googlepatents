from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelGooglepatentsSuggestResponseDoc = TypedDict('ModelGooglepatentsSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGooglepatentsSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGooglepatentsSuggestResponse = TypedDict('ModelGooglepatentsSuggestResponse', {
    'fetched_at': NotRequired[str],
    'field': NotRequired[str],
    'source_url': NotRequired[str],
    'suggestions': NotRequired[list[ModelGooglepatentsSuggestEntry]],
    'value': NotRequired[str],
}, total=False)

ModelGooglepatentsSuggestEntry = TypedDict('ModelGooglepatentsSuggestEntry', {
    'description': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelGooglepatentsSearchResponseDoc = TypedDict('ModelGooglepatentsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGooglepatentsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGooglepatentsSearchResponse = TypedDict('ModelGooglepatentsSearchResponse', {
    'fetched_at': NotRequired[str],
    'many_results': NotRequired[bool],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelGooglepatentsSearchResult]],
    'source_url': NotRequired[str],
    'top_assignees': NotRequired[list[ModelGooglepatentsFacetEntry]],
    'top_classifications': NotRequired[list[ModelGooglepatentsFacetEntry]],
    'top_inventors': NotRequired[list[ModelGooglepatentsFacetEntry]],
    'total_pages': NotRequired[int],
    'total_results': NotRequired[int],
}, total=False)

ModelGooglepatentsFacetEntry = TypedDict('ModelGooglepatentsFacetEntry', {
    'key': NotRequired[str],
    'value': NotRequired[int],
}, total=False)

ModelGooglepatentsSearchResult = TypedDict('ModelGooglepatentsSearchResult', {
    'assignee': NotRequired[str],
    'country_status': NotRequired[list[ModelGooglepatentsCountryStatus]],
    'detail_url': NotRequired[str],
    'filing_date': NotRequired[str],
    'grant_date': NotRequired[str],
    'inventor': NotRequired[str],
    'is_similar_document': NotRequired[bool],
    'language': NotRequired[str],
    'pdf_url': NotRequired[str],
    'priority_date': NotRequired[str],
    'publication_date': NotRequired[str],
    'publication_number': NotRequired[str],
    'snippet': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelGooglepatentsCountryStatus = TypedDict('ModelGooglepatentsCountryStatus', {
    'country_code': NotRequired[str],
    'state': NotRequired[str],
}, total=False)

ModelGooglepatentsRecentResponseDoc = TypedDict('ModelGooglepatentsRecentResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGooglepatentsRecentResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGooglepatentsRecentResponse = TypedDict('ModelGooglepatentsRecentResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'results': NotRequired[list[ModelGooglepatentsRecentEntry]],
    'source_url': NotRequired[str],
    'week': NotRequired[str],
}, total=False)

ModelGooglepatentsRecentEntry = TypedDict('ModelGooglepatentsRecentEntry', {
    'publication_number': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelGooglepatentsDetailResponseDoc = TypedDict('ModelGooglepatentsDetailResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGooglepatentsDetailResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGooglepatentsDetailResponse = TypedDict('ModelGooglepatentsDetailResponse', {
    'abstract': NotRequired[str],
    'application_number': NotRequired[str],
    'citations': NotRequired[list[ModelGooglepatentsCitedPatent]],
    'cited_by': NotRequired[list[ModelGooglepatentsCitedPatent]],
    'claims': NotRequired[list[str]],
    'claims_count': NotRequired[int],
    'classifications': NotRequired[list[ModelGooglepatentsClassification]],
    'country_code': NotRequired[str],
    'country_name': NotRequired[str],
    'current_assignees': NotRequired[list[str]],
    'description': NotRequired[list[str]],
    'expiration_date': NotRequired[str],
    'family_members': NotRequired[list[ModelGooglepatentsFamilyMember]],
    'fetched_at': NotRequired[str],
    'filing_date': NotRequired[str],
    'inventors': NotRequired[list[str]],
    'kind_code': NotRequired[str],
    'legal_status': NotRequired[str],
    'original_assignees': NotRequired[list[str]],
    'pdf_url': NotRequired[str],
    'prior_art_keywords': NotRequired[list[str]],
    'priority_date': NotRequired[str],
    'publication_date': NotRequired[str],
    'publication_number': NotRequired[str],
    'similar_documents': NotRequired[list[ModelGooglepatentsSimilarDocument]],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelGooglepatentsSimilarDocument = TypedDict('ModelGooglepatentsSimilarDocument', {
    'publication_date': NotRequired[str],
    'publication_number': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelGooglepatentsFamilyMember = TypedDict('ModelGooglepatentsFamilyMember', {
    'publication_date': NotRequired[str],
    'publication_number': NotRequired[str],
}, total=False)

ModelGooglepatentsClassification = TypedDict('ModelGooglepatentsClassification', {
    'code': NotRequired[str],
    'description': NotRequired[str],
    'is_cpc': NotRequired[bool],
}, total=False)

ModelGooglepatentsCitedPatent = TypedDict('ModelGooglepatentsCitedPatent', {
    'assignee': NotRequired[str],
    'priority_date': NotRequired[str],
    'publication_date': NotRequired[str],
    'publication_number': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelGooglepatentsCoverageResponseDoc = TypedDict('ModelGooglepatentsCoverageResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGooglepatentsCoverageResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGooglepatentsCoverageResponse = TypedDict('ModelGooglepatentsCoverageResponse', {
    'countries': NotRequired[list[ModelGooglepatentsCoverageCountry]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelGooglepatentsCoverageCountry = TypedDict('ModelGooglepatentsCoverageCountry', {
    'country_code': NotRequired[str],
    'years': NotRequired[list[ModelGooglepatentsCoverageYear]],
}, total=False)

ModelGooglepatentsCoverageYear = TypedDict('ModelGooglepatentsCoverageYear', {
    'applications': NotRequired[str],
    'grants': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelGooglepatentsClassificationResponseDoc = TypedDict('ModelGooglepatentsClassificationResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGooglepatentsClassificationResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGooglepatentsClassificationResponse = TypedDict('ModelGooglepatentsClassificationResponse', {
    'code': NotRequired[str],
    'description': NotRequired[list[str]],
    'fetched_at': NotRequired[str],
    'name': NotRequired[str],
    'relations': NotRequired[list[ModelGooglepatentsClassificationRelation]],
    'source_url': NotRequired[str],
}, total=False)

ModelGooglepatentsClassificationRelation = TypedDict('ModelGooglepatentsClassificationRelation', {
    'code': NotRequired[str],
    'description': NotRequired[str],
    'is_child': NotRequired[bool],
    'is_parent': NotRequired[bool],
    'is_related': NotRequired[bool],
    'name': NotRequired[str],
}, total=False)

GooglepatentsClassificationResponse = ModelGooglepatentsClassificationResponseDoc
GooglepatentsClassificationParams = TypedDict('GooglepatentsClassificationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'code': Required[str],
}, total=False)

GooglepatentsCoverageResponse = ModelGooglepatentsCoverageResponseDoc
GooglepatentsCoverageParams = TypedDict('GooglepatentsCoverageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GooglepatentsDetailResponse = ModelGooglepatentsDetailResponseDoc
GooglepatentsDetailParams = TypedDict('GooglepatentsDetailParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'number': Required[str],
    'lang': NotRequired[str],
}, total=False)

GooglepatentsRecentResponse = ModelGooglepatentsRecentResponseDoc
GooglepatentsRecentParams = TypedDict('GooglepatentsRecentParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'week': Required[str],
}, total=False)

GooglepatentsSearchResponse = ModelGooglepatentsSearchResponseDoc
GooglepatentsSearchParams = TypedDict('GooglepatentsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'inventor': NotRequired[str],
    'assignee': NotRequired[str],
    'country': NotRequired[str],
    'status': NotRequired[Literal['GRANT', 'APPLICATION']],
    'type': NotRequired[Literal['PATENT', 'DESIGN']],
    'language': NotRequired[Literal['ENGLISH', 'GERMAN', 'CHINESE', 'FRENCH', 'SPANISH', 'ARABIC', 'JAPANESE', 'KOREAN', 'PORTUGUESE', 'RUSSIAN', 'ITALIAN', 'DUTCH', 'SWEDISH', 'FINNISH', 'NORWEGIAN', 'DANISH']],
    'date_field': NotRequired[Literal['priority', 'filing', 'publication']],
    'before': NotRequired[str],
    'after': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'new', 'old']],
    'num': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

GooglepatentsSuggestResponse = ModelGooglepatentsSuggestResponseDoc
GooglepatentsSuggestParams = TypedDict('GooglepatentsSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'field': Required[Literal['inventor', 'assignee']],
    'value': Required[str],
}, total=False)

class GooglepatentsGroup:
    @overload
    def classification(self, **params: Unpack[GooglepatentsClassificationStreamParams]) -> BinaryIO: ...
    @overload
    def classification(self, **params: Unpack[GooglepatentsClassificationTextResponseParams]) -> str: ...
    @overload
    def classification(self, **params: Unpack[GooglepatentsClassificationDefaultParams]) -> GooglepatentsClassificationResponse: ...
    @overload
    def coverage(self, **params: Unpack[GooglepatentsCoverageStreamParams]) -> BinaryIO: ...
    @overload
    def coverage(self, **params: Unpack[GooglepatentsCoverageTextResponseParams]) -> str: ...
    @overload
    def coverage(self, **params: Unpack[GooglepatentsCoverageDefaultParams]) -> GooglepatentsCoverageResponse: ...
    @overload
    def detail(self, **params: Unpack[GooglepatentsDetailStreamParams]) -> BinaryIO: ...
    @overload
    def detail(self, **params: Unpack[GooglepatentsDetailTextResponseParams]) -> str: ...
    @overload
    def detail(self, **params: Unpack[GooglepatentsDetailDefaultParams]) -> GooglepatentsDetailResponse: ...
    @overload
    def recent(self, **params: Unpack[GooglepatentsRecentStreamParams]) -> BinaryIO: ...
    @overload
    def recent(self, **params: Unpack[GooglepatentsRecentTextResponseParams]) -> str: ...
    @overload
    def recent(self, **params: Unpack[GooglepatentsRecentDefaultParams]) -> GooglepatentsRecentResponse: ...
    @overload
    def search(self, **params: Unpack[GooglepatentsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[GooglepatentsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[GooglepatentsSearchDefaultParams]) -> GooglepatentsSearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[GooglepatentsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[GooglepatentsSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[GooglepatentsSuggestDefaultParams]) -> GooglepatentsSuggestResponse: ...

OperationId = Literal[
    'googlepatents-classification',
    'googlepatents-coverage',
    'googlepatents-detail',
    'googlepatents-recent',
    'googlepatents-search',
    'googlepatents-suggest',
]

class CrawloraClient:
    googlepatents: GooglepatentsGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['googlepatents-classification'],
        params: GooglepatentsClassificationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsClassificationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['googlepatents-coverage'],
        params: GooglepatentsCoverageParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsCoverageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['googlepatents-detail'],
        params: GooglepatentsDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsDetailResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['googlepatents-recent'],
        params: GooglepatentsRecentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsRecentResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['googlepatents-search'],
        params: GooglepatentsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['googlepatents-suggest'],
        params: GooglepatentsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['googlepatents-classification'],
        params: GooglepatentsClassificationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsClassificationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['googlepatents-coverage'],
        params: GooglepatentsCoverageParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsCoverageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['googlepatents-detail'],
        params: GooglepatentsDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsDetailResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['googlepatents-recent'],
        params: GooglepatentsRecentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsRecentResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['googlepatents-search'],
        params: GooglepatentsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['googlepatents-suggest'],
        params: GooglepatentsSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GooglepatentsSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class GooglePatentsClient(CrawloraClient):
    def __enter__(self) -> GooglePatentsClient: ...
    @overload
    def classification(self, **params: Unpack[GooglepatentsClassificationStreamParams]) -> BinaryIO: ...
    @overload
    def classification(self, **params: Unpack[GooglepatentsClassificationTextResponseParams]) -> str: ...
    @overload
    def classification(self, **params: Unpack[GooglepatentsClassificationDefaultParams]) -> GooglepatentsClassificationResponse: ...
    @overload
    def coverage(self, **params: Unpack[GooglepatentsCoverageStreamParams]) -> BinaryIO: ...
    @overload
    def coverage(self, **params: Unpack[GooglepatentsCoverageTextResponseParams]) -> str: ...
    @overload
    def coverage(self, **params: Unpack[GooglepatentsCoverageDefaultParams]) -> GooglepatentsCoverageResponse: ...
    @overload
    def detail(self, **params: Unpack[GooglepatentsDetailStreamParams]) -> BinaryIO: ...
    @overload
    def detail(self, **params: Unpack[GooglepatentsDetailTextResponseParams]) -> str: ...
    @overload
    def detail(self, **params: Unpack[GooglepatentsDetailDefaultParams]) -> GooglepatentsDetailResponse: ...
    @overload
    def recent(self, **params: Unpack[GooglepatentsRecentStreamParams]) -> BinaryIO: ...
    @overload
    def recent(self, **params: Unpack[GooglepatentsRecentTextResponseParams]) -> str: ...
    @overload
    def recent(self, **params: Unpack[GooglepatentsRecentDefaultParams]) -> GooglepatentsRecentResponse: ...
    @overload
    def search(self, **params: Unpack[GooglepatentsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[GooglepatentsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[GooglepatentsSearchDefaultParams]) -> GooglepatentsSearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[GooglepatentsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[GooglepatentsSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[GooglepatentsSuggestDefaultParams]) -> GooglepatentsSuggestResponse: ...

class AsyncGooglePatentsClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncGooglePatentsClient: ...
    googlepatents: _AsyncGooglepatentsGroup
    @overload
    async def classification(self, **params: Unpack[GooglepatentsClassificationStreamParams]) -> BinaryIO: ...
    @overload
    async def classification(self, **params: Unpack[GooglepatentsClassificationTextResponseParams]) -> str: ...
    @overload
    async def classification(self, **params: Unpack[GooglepatentsClassificationDefaultParams]) -> GooglepatentsClassificationResponse: ...
    @overload
    async def coverage(self, **params: Unpack[GooglepatentsCoverageStreamParams]) -> BinaryIO: ...
    @overload
    async def coverage(self, **params: Unpack[GooglepatentsCoverageTextResponseParams]) -> str: ...
    @overload
    async def coverage(self, **params: Unpack[GooglepatentsCoverageDefaultParams]) -> GooglepatentsCoverageResponse: ...
    @overload
    async def detail(self, **params: Unpack[GooglepatentsDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def detail(self, **params: Unpack[GooglepatentsDetailTextResponseParams]) -> str: ...
    @overload
    async def detail(self, **params: Unpack[GooglepatentsDetailDefaultParams]) -> GooglepatentsDetailResponse: ...
    @overload
    async def recent(self, **params: Unpack[GooglepatentsRecentStreamParams]) -> BinaryIO: ...
    @overload
    async def recent(self, **params: Unpack[GooglepatentsRecentTextResponseParams]) -> str: ...
    @overload
    async def recent(self, **params: Unpack[GooglepatentsRecentDefaultParams]) -> GooglepatentsRecentResponse: ...
    @overload
    async def search(self, **params: Unpack[GooglepatentsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[GooglepatentsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[GooglepatentsSearchDefaultParams]) -> GooglepatentsSearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[GooglepatentsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[GooglepatentsSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[GooglepatentsSuggestDefaultParams]) -> GooglepatentsSuggestResponse: ...

class _AsyncGooglepatentsGroup:
    @overload
    async def classification(self, **params: Unpack[GooglepatentsClassificationStreamParams]) -> BinaryIO: ...
    @overload
    async def classification(self, **params: Unpack[GooglepatentsClassificationTextResponseParams]) -> str: ...
    @overload
    async def classification(self, **params: Unpack[GooglepatentsClassificationDefaultParams]) -> GooglepatentsClassificationResponse: ...
    @overload
    async def coverage(self, **params: Unpack[GooglepatentsCoverageStreamParams]) -> BinaryIO: ...
    @overload
    async def coverage(self, **params: Unpack[GooglepatentsCoverageTextResponseParams]) -> str: ...
    @overload
    async def coverage(self, **params: Unpack[GooglepatentsCoverageDefaultParams]) -> GooglepatentsCoverageResponse: ...
    @overload
    async def detail(self, **params: Unpack[GooglepatentsDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def detail(self, **params: Unpack[GooglepatentsDetailTextResponseParams]) -> str: ...
    @overload
    async def detail(self, **params: Unpack[GooglepatentsDetailDefaultParams]) -> GooglepatentsDetailResponse: ...
    @overload
    async def recent(self, **params: Unpack[GooglepatentsRecentStreamParams]) -> BinaryIO: ...
    @overload
    async def recent(self, **params: Unpack[GooglepatentsRecentTextResponseParams]) -> str: ...
    @overload
    async def recent(self, **params: Unpack[GooglepatentsRecentDefaultParams]) -> GooglepatentsRecentResponse: ...
    @overload
    async def search(self, **params: Unpack[GooglepatentsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[GooglepatentsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[GooglepatentsSearchDefaultParams]) -> GooglepatentsSearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[GooglepatentsSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[GooglepatentsSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[GooglepatentsSuggestDefaultParams]) -> GooglepatentsSuggestResponse: ...

GooglepatentsClassificationDefaultParams = TypedDict('GooglepatentsClassificationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'code': Required[str],
}, total=False)

GooglepatentsClassificationTextResponseParams = TypedDict('GooglepatentsClassificationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'code': Required[str],
}, total=False)

GooglepatentsClassificationStreamParams = TypedDict('GooglepatentsClassificationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'code': Required[str],
}, total=False)

GooglepatentsCoverageDefaultParams = TypedDict('GooglepatentsCoverageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GooglepatentsCoverageTextResponseParams = TypedDict('GooglepatentsCoverageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GooglepatentsCoverageStreamParams = TypedDict('GooglepatentsCoverageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GooglepatentsDetailDefaultParams = TypedDict('GooglepatentsDetailDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'number': Required[str],
    'lang': NotRequired[str],
}, total=False)

GooglepatentsDetailTextResponseParams = TypedDict('GooglepatentsDetailTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'number': Required[str],
    'lang': NotRequired[str],
}, total=False)

GooglepatentsDetailStreamParams = TypedDict('GooglepatentsDetailStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'number': Required[str],
    'lang': NotRequired[str],
}, total=False)

GooglepatentsRecentDefaultParams = TypedDict('GooglepatentsRecentDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'week': Required[str],
}, total=False)

GooglepatentsRecentTextResponseParams = TypedDict('GooglepatentsRecentTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'week': Required[str],
}, total=False)

GooglepatentsRecentStreamParams = TypedDict('GooglepatentsRecentStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'week': Required[str],
}, total=False)

GooglepatentsSearchDefaultParams = TypedDict('GooglepatentsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'inventor': NotRequired[str],
    'assignee': NotRequired[str],
    'country': NotRequired[str],
    'status': NotRequired[Literal['GRANT', 'APPLICATION']],
    'type': NotRequired[Literal['PATENT', 'DESIGN']],
    'language': NotRequired[Literal['ENGLISH', 'GERMAN', 'CHINESE', 'FRENCH', 'SPANISH', 'ARABIC', 'JAPANESE', 'KOREAN', 'PORTUGUESE', 'RUSSIAN', 'ITALIAN', 'DUTCH', 'SWEDISH', 'FINNISH', 'NORWEGIAN', 'DANISH']],
    'date_field': NotRequired[Literal['priority', 'filing', 'publication']],
    'before': NotRequired[str],
    'after': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'new', 'old']],
    'num': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

GooglepatentsSearchTextResponseParams = TypedDict('GooglepatentsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'inventor': NotRequired[str],
    'assignee': NotRequired[str],
    'country': NotRequired[str],
    'status': NotRequired[Literal['GRANT', 'APPLICATION']],
    'type': NotRequired[Literal['PATENT', 'DESIGN']],
    'language': NotRequired[Literal['ENGLISH', 'GERMAN', 'CHINESE', 'FRENCH', 'SPANISH', 'ARABIC', 'JAPANESE', 'KOREAN', 'PORTUGUESE', 'RUSSIAN', 'ITALIAN', 'DUTCH', 'SWEDISH', 'FINNISH', 'NORWEGIAN', 'DANISH']],
    'date_field': NotRequired[Literal['priority', 'filing', 'publication']],
    'before': NotRequired[str],
    'after': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'new', 'old']],
    'num': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

GooglepatentsSearchStreamParams = TypedDict('GooglepatentsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'inventor': NotRequired[str],
    'assignee': NotRequired[str],
    'country': NotRequired[str],
    'status': NotRequired[Literal['GRANT', 'APPLICATION']],
    'type': NotRequired[Literal['PATENT', 'DESIGN']],
    'language': NotRequired[Literal['ENGLISH', 'GERMAN', 'CHINESE', 'FRENCH', 'SPANISH', 'ARABIC', 'JAPANESE', 'KOREAN', 'PORTUGUESE', 'RUSSIAN', 'ITALIAN', 'DUTCH', 'SWEDISH', 'FINNISH', 'NORWEGIAN', 'DANISH']],
    'date_field': NotRequired[Literal['priority', 'filing', 'publication']],
    'before': NotRequired[str],
    'after': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'new', 'old']],
    'num': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

GooglepatentsSuggestDefaultParams = TypedDict('GooglepatentsSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'field': Required[Literal['inventor', 'assignee']],
    'value': Required[str],
}, total=False)

GooglepatentsSuggestTextResponseParams = TypedDict('GooglepatentsSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'field': Required[Literal['inventor', 'assignee']],
    'value': Required[str],
}, total=False)

GooglepatentsSuggestStreamParams = TypedDict('GooglepatentsSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'field': Required[Literal['inventor', 'assignee']],
    'value': Required[str],
}, total=False)
