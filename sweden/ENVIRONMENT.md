# Sweden · Independent source inventory

27 December 2026. Metadata only, inspected after locking and calculating the baseline. No environmental values, maps, flight coordinates or exposure categories entered the model. No raster was digitized or linked to cases.

## SSM · Historical ground deposition

The [Swedish Radiation Safety Authority](https://www.stralsakerhetsmyndigheten.se/karttjanster) links to [this viewer](https://experience.arcgis.com/experience/9099f2f8a2ed41ae93d906fe321d176f). Credit as specified by the publisher: **Kartdata © Strålsäkerhetsmyndigheten**.

| Field | Verified metadata |
|---|---|
| Identity | [1986 web map](https://www.arcgis.com/sharing/rest/content/items/c78c8601f4b44b06b29f7f4da88f034a/data?f=json) → [layer description and use terms](https://www.arcgis.com/sharing/rest/content/items/26f1dbff730b4ab992a7a5b8ed732fce?f=json) → [public service](https://tiles-eu1.arcgis.com/U1ypai4imZPkCles/arcgis/rest/services/cs_2024/MapServer?f=json) |
| Reference time | Values refer to May 1986. Initial flights by SGAB and subsequent SGU surveys. This is a composite of different acquisition dates |
| Provenance issue | The layer says 1986–2024, service description 1986–2023, [viewer](https://www.arcgis.com/sharing/rest/content/items/9099f2f8a2ed41ae93d906fe321d176f?f=json) 1986–2022. Confirm actual input vintages before quantitative use |
| Interface | ArcGIS hosted tiled map, 256 × 256 MIXED tiles, service EPSG:3006 (SWEREF 99 TM). Capabilities Map, TilesOnly, Tilemap. exportTilesAllowed is false |
| Spatial support | Routine surveys at 30–60 m altitude, flight lines 200–400 m apart in selected areas. A 1998 survey covered much of Sweden at 18 km spacing. Composite resolution varies. Neither tile size nor flight-line spacing specifies an analytical pixel size |
| Terms | Public information, planning and visualization, with attribution. No open numeric-data license was verified. No permission to redistribute a derived raster is assumed |

## SGU · Product distinction

The Geological Survey of Sweden publishes an [airborne gamma overview specification](https://resource.sgu.se/dokument/produkter/geofysiska-flygmatningar-gammastralning-oversiktlig-beskrivning.pdf) for ASCII XYZ points in ZIP, interpolated on a 200 × 200 m grid. It describes potassium-40, uranium-238 and thorium-232. The [SGU open geological data terms](https://www.sgu.se/en/products/geological-data/about-sgus-geological-data/license-terms-for-sgus-geological-data/) describe CC0. That grid and license cannot be assigned to SSM's caesium layer. No independently downloadable SGU 1986 Cs-137 numeric grid with verified resolution and reuse terms was established in this search.

**Decision.** The public viewer supports visual reference. Quantitative use remains pending a source file with activity units, spatial support, coordinate system, measurement dates, decay correction, uncertainty, interpolation history and permission for reuse. No external request was sent. Cs-137 ground deposition would still require separate validation before use as a proxy for other radionuclides or human dose.
