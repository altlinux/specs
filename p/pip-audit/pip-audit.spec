%define pypi_name pip_audit

Name: pip-audit
Version: 2.10.1
Release: alt1

Summary: Audit Python project dependencies for known vulnerabilities

License: Apache-2.0
Group: Development/Python3
Url: https://github.com/pypa/pip-audit
# Source-url: https://github.com/pypa/pip-audit/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Patch0: pip-audit-flit4.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-flit-core
BuildRequires: python3-module-pytest python3-module-pretend
BuildRequires: python3-module-cachecontrol python3-module-filelock
BuildRequires: python3-module-cyclonedx python3-module-packaging
BuildRequires: python3-module-pip-api python3-module-pip-requirements-parser
BuildRequires: python3-module-requests python3-module-rich
BuildRequires: python3-module-tomli python3-module-tomli_w
BuildRequires: python3-module-platformdirs

%description
Audit Python environments, requirements files, and pyproject.toml projects
against the PyPI or OSV vulnerability databases. Supports JSON, Markdown
and CycloneDX output, dry runs, and automatic fixes.

%package -n python3-module-pip-audit
Summary: Python library for auditing project dependencies

Group: Development/Python3
# CacheControl filecache uses a hidden, optional import.
%py3_requires filelock

%description -n python3-module-pip-audit
Python implementation of pip-audit, including dependency collection,
vulnerability services and reporting formats.

%prep
%setup
%patch0 -p1

%build
%pyproject_build

%install
%pyproject_install

%check
# Some resolver tests use PyPI without an upstream online marker.
export PIP_NO_INDEX=1 PIP_RETRIES=0
%pyproject_run_pytest --skip-online \
    -k 'not fix_roundtrip and not source_fifo and not fix_explicit_subdep and not source_no_double_open'

%files
%_bindir/pip-audit

%files -n python3-module-pip-audit
%doc README* LICENSE
%python3_sitelibdir/pip_audit/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Fri Dec 04 2026 Vitaly Lipatov <lav@altlinux.ru> 2.10.1-alt1
- initial build for ALT Linux.

