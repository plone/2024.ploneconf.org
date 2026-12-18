# Changelog

<!-- You should *NOT* be adding new change log entries to this file.
     You should create a file in the news directory instead.
     For helpful instructions, please see:
     https://6.docs.plone.org/contributing/index.html#contributing-change-log-label
-->

<!-- towncrier release notes start -->

## 1.0.4 (2025-10-31)


- Redeploy for updated database. @fredvd


## 1.0.3 (2025-05-10)

- Scale backend containers back from 4 to 2 for a previous conf site. @fredvd


## 1.0.2 (2025-05-10)

- Add extra stack variables for site setup. @fredvd
- Update to Plone 6.0.15 to fix setuptools/autoinclude naming issues.
  @fredvd


## 1.0.1 (2025-05-10)

- Add DB_PORT to stack definition.  @fredvd
- Refactor env_file passing in GHA workflow for tag release. @fredvd
- Disable testing.ploneconf.org CI/CD deploy on merge to main. @fredvd
- But do keep CI and image build activated. @fredvd


## 1.0.0 (2023-11-28)

- Initial version [plone community]
