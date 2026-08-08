# Instrumentation Contract

| Event | Required properties | Trigger | Data status |
| --- | --- | --- | --- |
| `digest_open` | `digest_id`, `topic`, `language`, `anonymous_session_id` | Open detail view | Proposed |
| `source_open` | `digest_id`, `source_status`, `language` | Open source link | Proposed |
| `limitation_expand` | `digest_id`, `language` | Expand limitation | Proposed |
| `export_click` | `digest_id`, `format`, `language` | Request export | Proposed |

Events must not contain email, browser history, cookies, or raw private notes. No event volume is claimed until instrumented in a consented test.
