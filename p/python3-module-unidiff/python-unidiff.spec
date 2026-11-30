%def_with check

Name:               python3-module-unidiff
Version:            1.0.1
Release:            alt1

Summary:            Parse and interact with unified diff data
License:            MIT
Group:              Development/Python3
Url:                https://pypi.org/project/unidiff
Vcs:                https://github.com/matiasb/python-unidiff

Source:             %name-%version.tar

BuildArch:          noarch

BuildRequires(pre): rpm-build-python3
BuildRequires:      python3-module-setuptools python3-module-wheel

%description
Simple Python library to parse and interact with unified diff data.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc LICENSE *.md
%_bindir/unidiff
%python3_sitelibdir/unidiff
%python3_sitelibdir/%{pyproject_distinfo unidiff}

%changelog
* Mon Nov 30 2026 Nikita Shmatko <nash@altlinux.org> 1.0.1-alt1
- New version 1.0.1.
- Switched to pyproject build macros.
- Enabled tests.
- Packaged the license and README.

* Fri Jul 23 2021 Grigory Ustinov <grenka@altlinux.org> 0.1-alt1.3
- Drop python2 support.

* Wed May 16 2018 Andrey Bychkov <mrdrew@altlinux.org> 0.1-alt1.2
- (NMU) rebuild with python3.6

* Sun Mar 13 2016 Ivan Zakharyaschev <imz@altlinux.org> 0.1-alt1.1
- (NMU) rebuild with rpm-build-python3-0.1.9
  (for common python3/site-packages/ and auto python3.3-ABI dep when needed)

* Mon Sep 22 2014 Fr. Br. George <george@altlinux.ru> 0.1-alt1
- Initial build

