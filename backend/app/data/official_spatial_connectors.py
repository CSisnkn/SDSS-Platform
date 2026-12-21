"""Fail-closed connectors for official Indonesian spatial reference sources.

The connectors deliberately keep three source roles separate:

* BIG/One Map administrative boundaries;
* One Map provincial spatial plans (RTRW);
* KLHK annual 23-class land-cover references.

KLHK data is never substituted with the similarly named public One Map
``Peta Penutup Lahan`` layer.  The latter has a different schema and purpose.
The module downloads ArcGIS REST JSON/GeoJSON pages only; conversion to an
analysis format and scientific/authority approval are downstream gates.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import tempfile
from typing import Any, Callable, Iterable, Mapping, Protocol
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen


REGISTRY_SCHEMA = "official-spatial-source-registry/1.0"
SNAPSHOT_SCHEMA = "official-spatial-snapshot/1.0"
DISCOVERY_SCHEMA = "official-spatial-discovery/1.0"

ROLE_ADMIN_BOUNDARY = "ADMINISTRATIVE_BOUNDARY"
ROLE_SPATIAL_PLAN = "SPATIAL_PLAN_RTRW"
ROLE_LANDCOVER_REFERENCE = "AUTHORITATIVE_INSTITUTIONAL_LANDCOVER_REFERENCE"

BIG_BOUNDARY_LAYER_URL = (
    "https://geoservices.big.go.id/rbi/rest/services/"
    "BATASWILAYAH/BATAS_WILAYAH/MapServer/12"
)
ONEMAP_RTRW_LAYER_URL = (
    "https://kspservices.big.go.id/satupeta/rest/services/"
    "PUBLIK/PERENCANAAN_RUANG/MapServer/14"
)

KLHK_YEAR_SERVICES: dict[int, str] = {
    2021: (
        "https://geoportal.menlhk.go.id/server/rest/services/"
        "SIGAP_Interaktif/Penutupan_Lahan_2021/MapServer"
    ),
    2022: (
        "https://geoportal.menlhk.go.id/server/rest/services/"
        "SIGAP_Interaktif/Penutupan_Lahan_2022/MapServer"
    ),
}

KLHK_WEBMAP_ITEMS: dict[int, str] = {
    2023: "bee8de9b99384ba2b66a911329d2fe98",
    2024: "916c7ea0797949d98abcd7165c5bf910",
}

KLHK_CURRENT_YEAR_LAYERS: dict[int, str] = {
    2024: (
        "https://geoportal.planologi.kehutanan.go.id/server/rest/services/"
        "Peta_Interaktif_2026/PL2024_AR_50K/MapServer/0"
    ),
    2025: (
        "https://geoportal.planologi.kehutanan.go.id/server/rest/services/"
        "Peta_Interaktif_2026/PL_AR_250K/MapServer/0"
    ),
}

KLHK_CURRENT_CLASS_FIELDS: dict[int, str] = {
    2024: "PL2024_ID_50K",
    2025: "PL2025_ID_50K",
}

PROVINCES: dict[str, str] = {
    "banten": "Banten",
    "west_java": "Jawa Barat",
    "east_java": "Jawa Timur",
    "south_sulawesi": "Sulawesi Selatan",
    "southeast_sulawesi": "Sulawesi Tenggara",
    "gorontalo": "Gorontalo",
}

RTRW_PROVINCE_NAMES: dict[str, str] = {
    **PROVINCES,
    "banten": "PROVINSI BANTEN",
}

ONEMAP_HOSTS = frozenset({"geoservices.big.go.id", "kspservices.big.go.id"})
KLHK_HOSTS = frozenset({
    "geoportal.menlhk.go.id",
    "spatial.phl.menlhk.go.id",
    "geoportal.planologi.kehutanan.go.id",
})


class OfficialSpatialConnectorError(RuntimeError):
    """Raised when a source cannot satisfy the pinned connector contract."""


class SourceUnavailable(OfficialSpatialConnectorError):
    """Raised for DNS, HTTP, timeout, or upstream ArcGIS errors."""


class SourceContractError(OfficialSpatialConnectorError):
    """Raised when upstream metadata or features do not match the contract."""


@dataclass(frozen=True)
class SourceDescriptor:
    source_id: str
    organization: str
    role: str
    service_url: str
    expected_hosts: tuple[str, ...]
    layer_id: int | None = None
    expected_layer_name: str | None = None
    year: int | None = None
    native_class_count: int | None = None
    independent_ground_truth: bool = False
    model_prediction: bool = False
    can_replace_observations: bool = False
    legal_authority_validated: bool = False


@dataclass(frozen=True)
class FetchResult:
    url: str
    retrieved_at: str
    sha256: str
    byte_count: int
    payload: Mapping[str, Any]
    raw: bytes


class JsonTransport(Protocol):
    def fetch(
        self,
        url: str,
        params: Mapping[str, Any] | None = None,
        *,
        expected_hosts: Iterable[str],
        timeout: float = 30.0,
        max_bytes: int = 16 * 1024 * 1024,
    ) -> FetchResult: ...


class UrllibJsonTransport:
    """Bounded HTTPS JSON transport with source-host pinning."""

    user_agent = "GeoAI-SDSS-OfficialSpatialConnector/1.0"

    def fetch(
        self,
        url: str,
        params: Mapping[str, Any] | None = None,
        *,
        expected_hosts: Iterable[str],
        timeout: float = 30.0,
        max_bytes: int = 16 * 1024 * 1024,
    ) -> FetchResult:
        expected = frozenset(expected_hosts)
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.hostname not in expected:
            raise SourceContractError("SOURCE_URL_NOT_PINNED_HTTPS_HOST")
        if timeout <= 0 or timeout > 120:
            raise SourceContractError("SOURCE_TIMEOUT_OUT_OF_RANGE")
        if max_bytes <= 0 or max_bytes > 64 * 1024 * 1024:
            raise SourceContractError("SOURCE_RESPONSE_LIMIT_OUT_OF_RANGE")

        query = urlencode({key: str(value) for key, value in (params or {}).items()})
        request_url = f"{url}?{query}" if query else url
        request = Request(request_url, headers={"User-Agent": self.user_agent})
        try:
            with urlopen(request, timeout=timeout) as response:
                final = urlparse(response.geturl())
                if final.scheme != "https" or final.hostname not in expected:
                    raise SourceContractError("SOURCE_REDIRECT_HOST_MISMATCH")
                declared = response.headers.get("Content-Length")
                if declared and int(declared) > max_bytes:
                    raise SourceContractError("SOURCE_RESPONSE_TOO_LARGE")
                raw = response.read(max_bytes + 1)
        except SourceContractError:
            raise
        except (HTTPError, URLError, TimeoutError, OSError) as exc:
            raise SourceUnavailable(f"SOURCE_REQUEST_FAILED:{type(exc).__name__}") from exc
        if len(raw) > max_bytes:
            raise SourceContractError("SOURCE_RESPONSE_TOO_LARGE")
        try:
            payload = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise SourceContractError("SOURCE_RESPONSE_NOT_UTF8_JSON") from exc
        if not isinstance(payload, dict):
            raise SourceContractError("SOURCE_RESPONSE_OBJECT_REQUIRED")
        if payload.get("error"):
            error = payload["error"]
            code = error.get("code") if isinstance(error, dict) else None
            raise SourceUnavailable(f"SOURCE_ARCGIS_ERROR:{code}")
        return FetchResult(
            url=request_url,
            retrieved_at=datetime.now(timezone.utc).isoformat(),
            sha256=sha256(raw).hexdigest(),
            byte_count=len(raw),
            payload=payload,
            raw=raw,
        )


def _atomic_write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def _json_bytes(value: Mapping[str, Any]) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def _require_province(province_id: str) -> str:
    try:
        return PROVINCES[province_id]
    except KeyError as exc:
        raise SourceContractError("UNSUPPORTED_FIRST_GROUP_PROVINCE") from exc


def _quoted(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def source_registry() -> dict[str, Any]:
    descriptors = [
        asdict(OneMapBoundaryConnector.descriptor),
        asdict(OneMapRtrwConnector.descriptor),
    ]
    descriptors.extend(
        asdict(KlhkAnnualLandCoverConnector.descriptor_for_year(year))
        for year in (2021, 2022, 2023, 2024, 2025)
    )
    return {
        "schema_version": REGISTRY_SCHEMA,
        "sources": descriptors,
        "invariants": {
            "klhk_is_not_onemap_public_landcover": True,
            "native_klhk_23_classes_preserved": True,
            "independent_ground_truth": False,
            "worldcover_other_year_substitution_allowed": False,
        },
    }


class ArcGisLayerConnector:
    descriptor: SourceDescriptor
    required_fields: frozenset[str] = frozenset()

    def __init__(self, transport: JsonTransport | None = None) -> None:
        self.transport = transport or UrllibJsonTransport()

    def discover(self) -> dict[str, Any]:
        result = self.transport.fetch(
            self.descriptor.service_url,
            {"f": "pjson"},
            expected_hosts=self.descriptor.expected_hosts,
        )
        payload = result.payload
        if self.descriptor.layer_id is not None:
            if payload.get("type") != "Feature Layer":
                raise SourceContractError("ARCGIS_FEATURE_LAYER_REQUIRED")
            if self.descriptor.expected_layer_name and payload.get("name") != self.descriptor.expected_layer_name:
                raise SourceContractError("ARCGIS_LAYER_NAME_MISMATCH")
            names = {
                str(field.get("name")).lower()
                for field in payload.get("fields", [])
                if isinstance(field, dict) and field.get("name")
            }
            if not {name.lower() for name in self.required_fields}.issubset(names):
                raise SourceContractError("ARCGIS_REQUIRED_FIELDS_MISSING")
        return {
            "schema_version": DISCOVERY_SCHEMA,
            "status": "VERIFIED_REAL_SERVICE_METADATA",
            "authority_status": "IMPLEMENTED_UNVERIFIED",
            "source": asdict(self.descriptor),
            "metadata": {
                "name": payload.get("name"),
                "type": payload.get("type"),
                "geometry_type": payload.get("geometryType"),
                "max_record_count": payload.get("maxRecordCount"),
                "supported_query_formats": payload.get("supportedQueryFormats"),
                "service_description": payload.get("serviceDescription"),
            },
            "evidence": {
                "url": result.url,
                "retrieved_at": result.retrieved_at,
                "sha256": result.sha256,
                "byte_count": result.byte_count,
            },
            "limitations": [
                "서비스 metadata 확인은 법적 현행성·과학 정확도·프로젝트 통계 사용 승인이 아니다.",
                "기관 참조자료는 독립 ground truth가 아니다.",
            ],
        }

    def _download_query(
        self,
        *,
        where: str,
        out_fields: tuple[str, ...],
        output_dir: Path,
        include_geometry: bool,
        page_size: int,
        max_features: int,
        extra_params: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        if self.descriptor.layer_id is None:
            raise SourceContractError("QUERYABLE_LAYER_ID_REQUIRED")
        if page_size <= 0 or page_size > 1000:
            raise SourceContractError("PAGE_SIZE_OUT_OF_RANGE")
        if max_features <= 0 or max_features > 250_000:
            raise SourceContractError("MAX_FEATURES_OUT_OF_RANGE")
        output_dir = output_dir.resolve()
        if output_dir.exists():
            existing = list(output_dir.iterdir())
            metadata_only_partial = (
                len(existing) == 1
                and existing[0].name == "metadata.json"
                and existing[0].is_file()
            )
            if existing and not metadata_only_partial:
                raise SourceContractError("OUTPUT_DIRECTORY_NOT_EMPTY")
        output_dir.mkdir(parents=True, exist_ok=True)

        metadata = self.transport.fetch(
            self.descriptor.service_url,
            {"f": "pjson"},
            expected_hosts=self.descriptor.expected_hosts,
        )
        field_rows = [
            field for field in metadata.payload.get("fields", [])
            if isinstance(field, dict) and field.get("name")
        ]
        fields_by_lower = {str(field["name"]).lower(): str(field["name"]) for field in field_rows}
        resolved_out_fields: list[str] = []
        for requested in out_fields:
            resolved = fields_by_lower.get(requested.lower())
            if not resolved:
                raise SourceContractError("REQUESTED_OUTPUT_FIELDS_MISSING")
            if resolved not in resolved_out_fields:
                resolved_out_fields.append(resolved)
        object_id_field = next(
            (
                str(field["name"])
                for field in field_rows
                if field.get("type") == "esriFieldTypeOID"
            ),
            None,
        )
        if object_id_field is None:
            configured_oid = metadata.payload.get("objectIdField") or metadata.payload.get("objectIdFieldName")
            if configured_oid:
                object_id_field = fields_by_lower.get(str(configured_oid).lower())
        if object_id_field is None:
            object_id_field = fields_by_lower.get("objectid")
        if object_id_field is None:
            raise SourceContractError("ARCGIS_OBJECT_ID_FIELD_REQUIRED")
        if object_id_field not in resolved_out_fields:
            resolved_out_fields.insert(0, object_id_field)
        _atomic_write(output_dir / "metadata.json", metadata.raw)

        query_url = f"{self.descriptor.service_url}/query"
        offset = 0
        page_index = 0
        feature_count = 0
        page_evidence: list[dict[str, Any]] = []
        while True:
            params: dict[str, Any] = {
                "f": "geojson",
                "where": where,
                "outFields": ",".join(resolved_out_fields),
                "returnGeometry": str(include_geometry).lower(),
                "outSR": 4326,
                "resultOffset": offset,
                "resultRecordCount": page_size,
                "orderByFields": object_id_field,
            }
            params.update(extra_params or {})
            page = self.transport.fetch(
                query_url,
                params,
                expected_hosts=self.descriptor.expected_hosts,
                max_bytes=64 * 1024 * 1024,
            )
            features = page.payload.get("features")
            if not isinstance(features, list):
                raise SourceContractError("ARCGIS_FEATURES_ARRAY_REQUIRED")
            if len(features) > page_size:
                raise SourceContractError("ARCGIS_PAGE_EXCEEDS_REQUEST")
            feature_count += len(features)
            if feature_count > max_features:
                raise SourceContractError("ARCGIS_FEATURE_LIMIT_EXCEEDED")
            page_index += 1
            page_path = output_dir / "pages" / f"page-{page_index:05d}.geojson"
            _atomic_write(page_path, page.raw)
            page_evidence.append({
                "path": page_path.relative_to(output_dir).as_posix(),
                "sha256": page.sha256,
                "byte_count": page.byte_count,
                "feature_count": len(features),
                "url": page.url,
                "retrieved_at": page.retrieved_at,
            })
            if not features or len(features) < page_size:
                break
            offset += len(features)

        manifest = {
            "schema_version": SNAPSHOT_SCHEMA,
            "status": "DOWNLOADED_UNVERIFIED_AUTHORITY",
            "source": asdict(self.descriptor),
            "query": {
                "where": where,
                "out_fields": resolved_out_fields,
                "return_geometry": include_geometry,
                "out_sr": 4326,
                "page_size": page_size,
            },
            "metadata_evidence": {
                "path": "metadata.json",
                "sha256": metadata.sha256,
                "byte_count": metadata.byte_count,
                "url": metadata.url,
                "retrieved_at": metadata.retrieved_at,
            },
            "pages": page_evidence,
            "feature_count": feature_count,
            "page_count": page_index,
            "verification": {
                "transport_and_hash_verified": True,
                "legal_authority_validated": False,
                "scientific_accuracy_validated": False,
                "independent_ground_truth": False,
                "approved_for_project_statistics": False,
            },
        }
        _atomic_write(output_dir / "manifest.json", _json_bytes(manifest))
        return manifest


class OneMapBoundaryConnector(ArcGisLayerConnector):
    descriptor = SourceDescriptor(
        source_id="big-onemap-province-boundary-layer-12",
        organization="Badan Informasi Geospasial (BIG)",
        role=ROLE_ADMIN_BOUNDARY,
        service_url=BIG_BOUNDARY_LAYER_URL,
        expected_hosts=tuple(sorted(ONEMAP_HOSTS)),
        layer_id=12,
        expected_layer_name="Area Batas Wilayah Administrasi Provinsi",
    )
    required_fields = frozenset({"objectid", "wadmpr", "shape"})

    def download_province(
        self,
        province_id: str,
        output_dir: Path,
        *,
        page_size: int = 250,
    ) -> dict[str, Any]:
        local_name = _require_province(province_id)
        manifest = self._download_query(
            where=f"wadmpr={_quoted(local_name)}",
            out_fields=("wadmpr",),
            output_dir=output_dir,
            include_geometry=True,
            page_size=page_size,
            max_features=5_000,
        )
        manifest["province_id"] = province_id
        _atomic_write(output_dir.resolve() / "manifest.json", _json_bytes(manifest))
        return manifest


class OneMapRtrwConnector(ArcGisLayerConnector):
    descriptor = SourceDescriptor(
        source_id="big-onemap-rtrwp-layer-14",
        organization="Sekretariat Kebijakan Satu Peta / BIG",
        role=ROLE_SPATIAL_PLAN,
        service_url=ONEMAP_RTRW_LAYER_URL,
        expected_hosts=tuple(sorted(ONEMAP_HOSTS)),
        layer_id=14,
        expected_layer_name="RTRWP",
    )
    required_fields = frozenset({
        "objectid", "namobj", "wadmpr", "rtrppr", "nothpd", "metadata", "shape"
    })

    def download_province(
        self,
        province_id: str,
        output_dir: Path,
        *,
        page_size: int = 1000,
    ) -> dict[str, Any]:
        _require_province(province_id)
        remote_name = RTRW_PROVINCE_NAMES[province_id]
        manifest = self._download_query(
            where=f"wadmpr={_quoted(remote_name)}",
            out_fields=("namobj", "remark", "wadmpr", "rtrppr", "nothpd", "metadata", "srs_id"),
            output_dir=output_dir,
            include_geometry=True,
            page_size=page_size,
            max_features=100_000,
        )
        manifest["province_id"] = province_id
        _atomic_write(output_dir.resolve() / "manifest.json", _json_bytes(manifest))
        return manifest


class KlhkAnnualLandCoverConnector:
    """Discover and download KLHK annual native land-cover layers.

    Discovery is separate from materialisation because KLHK has published
    different ArcGIS service layouts across years.  The caller must use a
    discovered, pinned KLHK layer URL and an explicit 23-class field.
    """

    def __init__(self, transport: JsonTransport | None = None) -> None:
        self.transport = transport or UrllibJsonTransport()

    @staticmethod
    def descriptor_for_year(year: int) -> SourceDescriptor:
        layer_id: int | None = None
        expected_layer_name: str | None = None
        if year in KLHK_CURRENT_YEAR_LAYERS:
            url = KLHK_CURRENT_YEAR_LAYERS[year]
            layer_id = int(url.rsplit("/", 1)[-1])
            expected_layer_name = "PL2024_AR_50K" if year == 2024 else "PL2025_AR_50K"
        elif year in KLHK_YEAR_SERVICES:
            url = KLHK_YEAR_SERVICES[year]
        elif year in KLHK_WEBMAP_ITEMS:
            item = KLHK_WEBMAP_ITEMS[year]
            url = f"https://spatial.phl.menlhk.go.id/portal/sharing/rest/content/items/{item}/data"
        else:
            raise SourceContractError("KLHK_YEAR_NOT_DISCOVERED")
        return SourceDescriptor(
            source_id=f"klhk-annual-landcover-{year}",
            organization="Kementerian Lingkungan Hidup dan Kehutanan (KLHK)",
            role=ROLE_LANDCOVER_REFERENCE,
            service_url=url,
            expected_hosts=tuple(sorted(KLHK_HOSTS)),
            layer_id=layer_id,
            expected_layer_name=expected_layer_name,
            year=year,
            native_class_count=23,
        )

    def discover_year(self, year: int) -> dict[str, Any]:
        descriptor = self.descriptor_for_year(year)
        result = self.transport.fetch(
            descriptor.service_url,
            {"f": "pjson" if year in KLHK_YEAR_SERVICES else "json"},
            expected_hosts=descriptor.expected_hosts,
        )
        candidates: list[dict[str, Any]] = []
        if year in KLHK_CURRENT_YEAR_LAYERS:
            if result.payload.get("type") != "Feature Layer":
                raise SourceContractError("KLHK_FEATURE_LAYER_REQUIRED")
            if descriptor.expected_layer_name and result.payload.get("name") != descriptor.expected_layer_name:
                raise SourceContractError("KLHK_LAYER_NAME_MISMATCH")
            field_names = {
                str(field.get("name"))
                for field in result.payload.get("fields", [])
                if isinstance(field, dict) and field.get("name")
            }
            expected_class_field = KLHK_CURRENT_CLASS_FIELDS[year]
            if expected_class_field not in field_names:
                raise SourceContractError("KLHK_NATIVE_CLASS_FIELD_MISSING")
            candidates.append({
                "title": result.payload.get("name"),
                "layer_id": descriptor.layer_id,
                "layer_url": descriptor.service_url,
                "native_class_field": expected_class_field,
                "capabilities": result.payload.get("capabilities"),
                "supported_query_formats": result.payload.get("supportedQueryFormats"),
                "copyright_text": result.payload.get("copyrightText"),
            })
        elif year in KLHK_YEAR_SERVICES:
            layers = result.payload.get("layers")
            if not isinstance(layers, list):
                raise SourceContractError("KLHK_MAPSERVER_LAYERS_REQUIRED")
            for layer in layers:
                if not isinstance(layer, dict) or not isinstance(layer.get("id"), int):
                    continue
                candidates.append({
                    "title": layer.get("name"),
                    "layer_id": layer["id"],
                    "layer_url": f"{descriptor.service_url}/{layer['id']}",
                })
        else:
            layers = result.payload.get("operationalLayers")
            if not isinstance(layers, list):
                raise SourceContractError("KLHK_WEBMAP_OPERATIONAL_LAYERS_REQUIRED")
            token = str(year)
            for layer in layers:
                if not isinstance(layer, dict):
                    continue
                title = str(layer.get("title") or "")
                url = layer.get("url")
                if token not in title or "penutupan lahan" not in title.lower() or not isinstance(url, str):
                    continue
                parsed = urlparse(url)
                if parsed.scheme != "https" or parsed.hostname not in KLHK_HOSTS:
                    raise SourceContractError("KLHK_WEBMAP_LAYER_HOST_MISMATCH")
                candidates.append({"title": title, "layer_id": None, "layer_url": url})
        return {
            "schema_version": DISCOVERY_SCHEMA,
            "status": "DISCOVERED_LAYER_CANDIDATES_UNVERIFIED",
            "source": asdict(descriptor),
            "candidates": candidates,
            "evidence": {
                "url": result.url,
                "retrieved_at": result.retrieved_at,
                "sha256": result.sha256,
                "byte_count": result.byte_count,
            },
            "verification": {
                "native_23_class_schema_verified": False,
                "legal_authority_validated": False,
                "scientific_accuracy_validated": False,
                "independent_ground_truth": False,
                "onemap_landcover_fallback_used": False,
            },
        }

    def snapshot_year_metadata(self, year: int, output_dir: Path) -> dict[str, Any]:
        """Preserve exact official layer metadata and a bounded query-access probe.

        This is intentionally not reported as a spatial-data download.  Some
        public KLHK map services advertise Query in metadata while rejecting
        the query operation.  That denial is preserved as evidence rather than
        bypassed or silently replaced by another provider.
        """
        descriptor = self.descriptor_for_year(year)
        if year not in KLHK_CURRENT_YEAR_LAYERS:
            raise SourceContractError("KLHK_CURRENT_LAYER_METADATA_REQUIRED")
        output_dir = output_dir.resolve()
        if output_dir.exists() and any(output_dir.iterdir()):
            raise SourceContractError("OUTPUT_DIRECTORY_NOT_EMPTY")
        output_dir.mkdir(parents=True, exist_ok=True)
        metadata = self.transport.fetch(
            descriptor.service_url,
            {"f": "pjson"},
            expected_hosts=descriptor.expected_hosts,
        )
        if metadata.payload.get("type") != "Feature Layer":
            raise SourceContractError("KLHK_FEATURE_LAYER_REQUIRED")
        class_field = KLHK_CURRENT_CLASS_FIELDS[year]
        names = {
            str(field.get("name"))
            for field in metadata.payload.get("fields", [])
            if isinstance(field, dict) and field.get("name")
        }
        if class_field not in names:
            raise SourceContractError("KLHK_NATIVE_CLASS_FIELD_MISSING")
        _atomic_write(output_dir / "service-metadata.json", metadata.raw)

        query_status = "QUERY_ACCESS_VERIFIED"
        query_reason: str | None = None
        query_evidence: dict[str, Any] | None = None
        try:
            probe = self.transport.fetch(
                f"{descriptor.service_url}/query",
                {
                    "f": "json",
                    "where": "1=0",
                    "outFields": "OBJECTID",
                    "returnGeometry": "false",
                    "resultRecordCount": 1,
                },
                expected_hosts=descriptor.expected_hosts,
            )
            query_evidence = {
                "url": probe.url,
                "retrieved_at": probe.retrieved_at,
                "sha256": probe.sha256,
                "byte_count": probe.byte_count,
            }
        except OfficialSpatialConnectorError as exc:
            query_status = "BLOCKED_PUBLIC_MAPSERVICE_QUERY"
            query_reason = str(exc)

        manifest = {
            "schema_version": SNAPSHOT_SCHEMA,
            "status": (
                "METADATA_DOWNLOADED_QUERY_VERIFIED"
                if query_status == "QUERY_ACCESS_VERIFIED"
                else "METADATA_DOWNLOADED_SPATIAL_QUERY_BLOCKED"
            ),
            "source": asdict(descriptor),
            "native_class_field": class_field,
            "native_class_count_expected": 23,
            "metadata_evidence": {
                "path": "service-metadata.json",
                "url": metadata.url,
                "retrieved_at": metadata.retrieved_at,
                "sha256": metadata.sha256,
                "byte_count": metadata.byte_count,
            },
            "query_access": {
                "status": query_status,
                "reason_code": query_reason,
                "evidence": query_evidence,
            },
            "verification": {
                "official_metadata_downloaded": True,
                "spatial_features_downloaded": False,
                "shapefile_downloaded": False,
                "legal_reuse_approved": False,
                "independent_ground_truth": False,
                "onemap_landcover_fallback_used": False,
            },
        }
        _atomic_write(output_dir / "manifest.json", _json_bytes(manifest))
        return manifest

    def discover_year_safe(self, year: int) -> dict[str, Any]:
        try:
            return self.discover_year(year)
        except OfficialSpatialConnectorError as exc:
            return {
                "schema_version": DISCOVERY_SCHEMA,
                "status": "BLOCKED_SOURCE_ENDPOINT_UNREACHABLE",
                "source": asdict(self.descriptor_for_year(year)),
                "reason_code": str(exc),
                "candidates": [],
                "verification": {
                    "native_23_class_schema_verified": False,
                    "download_verified": False,
                    "onemap_landcover_fallback_used": False,
                },
            }

    def download_by_envelope(
        self,
        *,
        year: int,
        layer_url: str,
        class_field: str,
        envelope: tuple[float, float, float, float],
        output_dir: Path,
        page_size: int = 1000,
        max_features: int = 250_000,
    ) -> dict[str, Any]:
        descriptor = self.descriptor_for_year(year)
        parsed = urlparse(layer_url)
        if parsed.scheme != "https" or parsed.hostname not in KLHK_HOSTS:
            raise SourceContractError("KLHK_LAYER_URL_NOT_PINNED")
        if "/MapServer/" not in parsed.path or not parsed.path.rsplit("/", 1)[-1].isdigit():
            raise SourceContractError("KLHK_FEATURE_LAYER_URL_REQUIRED")
        if not class_field or len(class_field) > 64 or not class_field.replace("_", "").isalnum():
            raise SourceContractError("KLHK_CLASS_FIELD_INVALID")
        xmin, ymin, xmax, ymax = envelope
        if not (-180 <= xmin < xmax <= 180 and -90 <= ymin < ymax <= 90):
            raise SourceContractError("KLHK_ENVELOPE_INVALID")

        layer_id = int(parsed.path.rsplit("/", 1)[-1])
        layer_descriptor = SourceDescriptor(
            **{**asdict(descriptor), "service_url": layer_url, "layer_id": layer_id}
        )

        class _PinnedKlhkLayer(ArcGisLayerConnector):
            pass

        connector = _PinnedKlhkLayer(self.transport)
        connector.descriptor = layer_descriptor
        connector.required_fields = frozenset({class_field})
        manifest = connector._download_query(
            where="1=1",
            out_fields=(class_field,),
            output_dir=output_dir,
            include_geometry=True,
            page_size=page_size,
            max_features=max_features,
            extra_params={
                "geometry": f"{xmin},{ymin},{xmax},{ymax}",
                "geometryType": "esriGeometryEnvelope",
                "inSR": 4326,
                "spatialRel": "esriSpatialRelIntersects",
            },
        )
        manifest["year"] = year
        manifest["native_class_field"] = class_field
        manifest["native_class_count_expected"] = 23
        manifest["aoi_envelope_wgs84"] = list(envelope)
        manifest["verification"]["native_23_class_schema_verified"] = False
        manifest["verification"]["onemap_landcover_fallback_used"] = False
        _atomic_write(output_dir.resolve() / "manifest.json", _json_bytes(manifest))
        return manifest

