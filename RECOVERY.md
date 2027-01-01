# Recovery

Record last known good commit and SHA-256 of all release bundles. Restore in an isolated checkout, verify hashes, run python validate_skills.py and compare manifest and fixtures. Request owner approval before replacing published artifacts. Do not assume a source commit equals the live Hub release.
