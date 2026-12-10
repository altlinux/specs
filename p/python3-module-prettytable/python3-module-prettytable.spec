%define _unpackaged_files_terminate_build 1

%define oname prettytable

%def_with check

Name: 	 python3-module-%oname
Version: 3.19.0
Release: alt1

Summary: Python library for displaying tabular data in ASCII tables
License: BSD-3-Clause
Group:   Development/Python3
Url:     https://pypi.org/project/prettytable
Vcs:     https://github.com/prettytable/prettytable

BuildArch: noarch

Source:  %name-%version.tar

Patch:	 %name-%version-%release.patch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-wheel python3-module-setuptools
BuildRequires: python3-module-setuptools_scm
BuildRequires: python3-module-hatchling
BuildRequires: python3-module-hatch-vcs

%if_with check
BuildRequires: python3-module-pytest
BuildRequires: python3-module-pytest-lazy-fixtures
BuildRequires: python3-module-wcwidth
BuildRequires: python3-modules-sqlite3
%endif

# Python autoreq misses the lazy import of wcwidth used to render tables.
Requires: python3-module-wcwidth

%description
PrettyTable is a simple Python library designed to make it quick and
easy to represent tabular data in visually appealing ASCII tables. It
was inspired by the ASCII tables used in the PostgreSQL shell psql.
PrettyTable allows for selection of which columns are to be printed,
independent alignment of columns (left or right justified or centred)
and printing of "sub-tables" by specifying a row range.

%prep
%setup
%patch -p1

%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%version
%pyproject_build

%install
export SETUPTOOLS_SCM_PRETEND_VERSION=%version
%pyproject_install

%check
%pyproject_run_pytest tests

%files
%doc README.md LICENSE CHANGELOG.md
%python3_sitelibdir/%oname/
%python3_sitelibdir/%{pyproject_distinfo %oname}

%changelog
* Thu Dec 03 2026 Nikita Shmatko <nash@altlinux.org> 3.19.0-alt1
- 3.19.0 (closes: #58494)
- switched to pyproject build macros
- enabled tests
- added missing wcwidth runtime dependency

* Wed Apr 07 2021 Alexey Shabalin <shaba@altlinux.org> 2.1.0-alt1
- 2.1.0

* Fri May 25 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 0.10-alt2.g4676e41
- NMU: packaged egg-info files.

* Mon May 14 2018 L.A. Kostis <lakostis@altlinux.ru> 0.10-alt1.g4676e41
- GIT 4676e41.
- Added boxchar changes from https://github.com/platomav/PTable (need MCExtractor to work).
- Disable tests (as they rely on coverage %% rather than exit code).

* Sun Mar 13 2016 Ivan Zakharyaschev <imz@altlinux.org> 0.7.2-alt2.1
- (NMU) rebuild with rpm-build-python3-0.1.9
  (for common python3/site-packages/ and auto python3.3-ABI dep when needed)

* Sat Feb 07 2015 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.7.2-alt2
- Added provides: prettytable

* Sat Feb 07 2015 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.7.2-alt1
- Version 0.7.2
- Added module for Python 3

* Mon Sep 17 2012 Pavel Shilovsky <piastry@altlinux.org> 0.6.1-alt1
- Initial release for Sisyphus (based on Fedora)
