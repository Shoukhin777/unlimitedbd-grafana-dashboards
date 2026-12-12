# UnlimitedBD Grafana Dashboards

Created and owned by Shoukhin.

Generate a portable classic Grafana dashboard JSON definition for the UnlimitedBD network exporter with fixed Prometheus expressions and operator-selected datasource UID.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Redirect the example JSON output into a new dashboard file, then import manually into Grafana after setting the correct datasource UID. Classic dashboard schema compatibility must be checked against the operator's Grafana version.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Dashboard UID, title, Prometheus datasource UID and refresh interval from a fixed set.

Output: Grafana classic dashboard JSON with source availability, traffic, packet, error and drop panels.

Limitations: Generates JSON only; no Grafana login, API deployment, query execution or dashboard import verification. Target datasource must scrape the accompanying exporter. Aggregate counters include virtual interfaces; resets and interface changes affect rates.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Grafana #Dashboards #Prometheus #Observability #Monitoring #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
