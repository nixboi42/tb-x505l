# Dependency graph

```mermaid
flowchart TD
  SMB[SMB5 platform driver] --> LIB[smb5-lib and register definitions]
  LIB --> BM[battery manager and step-chg-jeita]
  LIB --> FLASH[storm-watch and schgm-flash]
  SMB --> BASE[SPMI parent regmap / IRQ / regulator / extcon]
  BM --> V[Votable framework]
  LIB --> V
  QG[QG platform driver] --> U[qg-util / qg-soc / qg-sdam]
  QG --> FG[fg-alg / profile tables / interpolation]
  QG --> V
  FG --> P[Battery-data selection / both profiles]
  BM --> P
  QG --> ADC[IIO adapter / battery ID / supplier temperature]
  SMB --> ADC
  U --> NV[SDAM persistence adapter]
  QG --> USER[QG userspace UAPI consumer: unresolved]
  SMB --> BOARD[USB/pogo and OEM thermal policy adapters]
```

The diagram summarizes the implementation boundaries. raw/dependency-graph.json contains the complete driver Kbuild/direct-private-header graph separately for SMB5 and QG; standard kernel headers terminate in their existing subsystem, rather than becoming new imported drivers. SOURCE_DEPENDENCIES.md classifies each boundary and SYMBOL_AND_HEADER_INVENTORY.md lists every recorded header and symbol. Conditional features remain in the graph until their configuration and topology prove them unnecessary. An optional label is not permission to replace a safety callback with a stub.
