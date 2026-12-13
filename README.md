# AI-Powered SOC Course

**SOORIN Security Solutions** · 100-hour defensive cybersecurity course

A structured learning workspace for technical lessons, student and instructor guides, labs, quizzes, synthetic datasets, Splunk detection engineering and AI-powered SOC capstones.

## Getting started
1. [Course overview](docs/course-overview.md) · [100-hour roadmap](docs/learning-path.md)
2. [Modules](modules/README.md)
3. [Hands-on lab 01](labs/lab-01-detection-as-code/README.md) (no GPU or Splunk required)
4. [Assignments](exercises/README.md) · [Detection library](detections/README.md)

## Repository structure
| Path | Content |
|---|---|
| `modules/` | 11 sequential units and learning outcomes |
| `student/` & `instructor/` | Student readings and teaching notes |
| `labs/` & `exercises/` | Reproducible labs, assessments and quizzes |
| `datasets/` & `scripts/` | Synthetic telemetry and offline generators |
| `detections/` & `tests/` | SPL, detection metadata, Python unit tests |
| `notebooks/` | Planned ML/LLM notebooks |
| `architecture/` & `assets/` | Reference designs and original diagrams |
| `slides/` & `capstone/` | Presentations and final project |
| `docs/` | Curriculum, source references, course policies |

**Current status:** Initial structure with one implemented example lab, sample SPL and tests. The remaining lessons and labs are planned, not complete. Course materials are original or linked; third-party copyrighted materials are not reproduced.

**Security:** synthetic/authorized data only. Do not commit credentials, private customer logs, student PII, copied vendor courseware, or production SOAR action tokens. High-impact actions need human approval.

See [security policy](SECURITY.md), [contributing](CONTRIBUTING.md) and [rights notice](LICENSE-NOTICE.md).
