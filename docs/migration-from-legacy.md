# Migration From Legacy Skills

The repository used to expose several separate presentation/research skills. They are now consolidated.

| Legacy entry | New entry |
| --- | --- |
| `ppt-layout-director` | `deliverable-director` |
| `pptx-huawei` | `deliverable-director` with `style_system: huawei_white_gray_red` |
| `paper-survey` | `paper-research` with `mode: survey_report` |
| `hci-paper-insight` | `paper-research` with `mode: one_pager` |
| `huawei-competitive-research` | `competitive-research` |
| `huawei-product-analyzer` | `competitive-research` with `mode: product_deep_dive` |
| `patent-prb-writer` | `patent-prb` |

## New Content Engines

- `design-communication`
- `paper-research`
- `competitive-research`
- `user-research-synthesis`
- `patent-prb`

All visual/file deliverables should pass through `deliverable-director` first.

## New Output Layer

- `slidev`
- `pptx`
- `pdf`
- `doc`

In this public repository, `pptx` and `pdf` are wrapper skills because some private runtime helper files cannot be redistributed.
