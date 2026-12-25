%define _unpackaged_files_terminate_build 1

%def_with check

Name:    python3-module-bc-detect-secrets
Version: 1.5.52
Release: alt2

Summary: Tool of detecting and preventing secrets in code
License: Apache-2.0
Group:   Development/Python3
Url: 	 https://pypi.org/project/bc-detect-secrets
Vcs:     https://github.com/bridgecrewio/detect-secrets

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools python3-module-wheel

%if_with check
BuildRequires: git-core
BuildRequires: python3-module-pytest
BuildRequires: python3-module-responses
BuildRequires: python3-module-yaml
BuildRequires: python3-module-unidiff
BuildRequires: python3-module-pyahocorasick
BuildRequires: python3-module-gibberish-detector
%endif

# Git subprocess calls and the lazy unidiff import are not detected automatically.
Requires: git-core
Requires: python3-module-unidiff

Patch: python3-module-bc-detect-secrets-1.5.52-fix-diff-fixture.patch

BuildArch: noarch

Source: %name-%version.tar

%description
bc-detect-secrets is a tool for detecting secrets in source code.
It provides mechanisms for preventing new secrets from entering a
codebase, detecting bypassed checks, and maintaining a baseline of
known secrets.

This project is a Bridgecrew-maintained fork of Yelp's detect-secrets.

%prep
%setup
%autopatch -p1

%build
%pyproject_build

%install
%pyproject_install

%check
# Tests expect git-tracked fixture files.
git init -q
git add test_data

%pyproject_run_pytest tests

%files
%doc *.md LICENSE
%_bindir/detect-secrets
%_bindir/detect-secrets-hook
%python3_sitelibdir/detect_secrets/
%python3_sitelibdir/%{pyproject_distinfo bc_detect_secrets}

%changelog
* Wed Dec 23 2026 Nikita Shmatko <nash@altlinux.org> 1.5.52-alt2
- Added missing build dependency on PyYAML.

* Thu Oct 15 2026 Nikita Shmatko <nash@altlinux.org> 1.5.52-alt1
- Initial build for Sisyphus.
