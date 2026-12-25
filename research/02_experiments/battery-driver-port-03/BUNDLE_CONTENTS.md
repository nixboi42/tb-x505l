# Evidence bundle contents

18 requested reports; 12 Phase-A source files; 12 unchanged donor diagnostic C/header inputs; separate preserved Phase-A patch; source/donor SHA manifests; exact accepted config and tool versions; Phase-A rebuilt common module (not SMB5), full common imports/exports/ELF metadata; failed native donor and thermal compiler diagnostics; sanitizer host harnesses, extraction receipts and results; worktree/stock-resource/property/candidate/integrity receipts and reproducible scripts.

No Phase-B patch, SMB5 module, enabled DT fragment or deployment artifact exists. source/ is the Phase-A baseline. staging/ is unchanged donor input. tests/ contains host-only fixtures/excerpts, with one explicitly documented APSD induction-variable adaptation. Full SMB5 closure remains unverified.

FILE_SHA256SUMS hashes every output file except the manifest and its EVIDENCE_SHA256 receipt; EVIDENCE_SHA256.txt hashes that manifest. Prior-phase manifests were verified unchanged. See VERIFICATION.json and raw/final-integrity.json for scope and measured results.
