%define pypi_name claude-agent-sdk
%define mod_name claude_agent_sdk

Name: python3-module-%pypi_name
Version: 0.2.194
Release: alt1

Summary: Python SDK for Claude Code
License: MIT
Group: Development/Python3

URL: https://github.com/anthropics/claude-agent-sdk-python

BuildArch: noarch

# Source-url: %__pypi_url %mod_name
Source: %name-%version.tar

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-hatchling

%description
Python SDK for Claude Code that enables programmatic interaction with Claude
through async functions and bidirectional conversations.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Tue Dec 15 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.194-alt1
- new version 0.2.194

* Sat Oct 31 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.176-alt1
- new version 0.2.176

* Sun Oct 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.165-alt1
- new version 0.2.165

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.121-alt1
- new version 0.2.121

* Tue Mar 10 2026 Vitaly Lipatov <lav@altlinux.ru> 0.1.46-alt1
- new version 0.1.46

* Mon Jan 20 2025 Vitaly Lipatov <lav@altlinux.ru> 0.1.20-alt1
- initial build for ALT Sisyphus
