%define _unpackaged_files_terminate_build 1
%define oname xmltodict

%def_with check

Name: python3-module-%oname
Version: 1.1.1
Release: alt1

Summary: Makes working with XML feel like you are working with JSON

License: MIT
Group: Development/Python3
Url: https://pypi.org/project/xmltodict
Vcs: https://github.com/martinblech/xmltodict

Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
%if_with check
BuildRequires: python3-module-pytest
%endif

%py3_provides %oname

%description
xmltodict is a Python module that makes working with XML feel like you
are working with JSON.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -v

%files
%doc *.md
%python3_sitelibdir/*

%changelog
* Tue Dec 15 2026 Vitaly Lipatov <lav@altlinux.ru> 1.1.1-alt1
- New version 1.1.1.

* Tue Dec 08 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.5-alt1
- New version 1.0.5.

* Mon Feb 23 2026 Nikita Panov <nexxy@altlinux.org> 1.0.4-alt1
- New version 1.0.4.

* Thu Oct 02 2025 Nikita Panov <nexxy@altlinux.org> 1.0.2-alt1
- New version 1.0.2.

* Mon Sep 15 2025 Anton Vyatkin <toni@altlinux.org> 1.0.0-alt1
- New version 1.0.0.

* Tue Sep 09 2025 Anton Vyatkin <toni@altlinux.org> 0.15.1-alt1
- New version 0.15.1.

* Fri Sep 05 2025 Anton Vyatkin <toni@altlinux.org> 0.15.0-alt1
- New version 0.15.0.

* Thu Oct 17 2024 Anton Vyatkin <toni@altlinux.org> 0.14.2-alt1
- New version 0.14.2.

* Thu Oct 10 2024 Anton Vyatkin <toni@altlinux.org> 0.14.1-alt1
- New version 0.14.1.

* Wed Oct 09 2024 Anton Vyatkin <toni@altlinux.org> 0.14.0-alt1
- New version 0.14.0.
- Move to pyproject macroses.
- Move to gear remotes.

* Mon Apr 10 2023 Anton Vyatkin <toni@altlinux.org> 0.13.0-alt2
- Fix BuildRequires

* Mon Jul 18 2022 Vitaly Lipatov <lav@altlinux.ru> 0.13.0-alt1
- new version 0.13.0 (with rpmrb script)

* Mon Jul 05 2021 Vitaly Lipatov <lav@altlinux.ru> 0.12.0-alt1
- build python3 module separately
- new version (0.12.0) with rpmgs script

* Fri Feb 02 2018 Stanislav Levin <slev@altlinux.org> 0.11.0-alt1.1
- (NMU) Fix Requires and BuildRequires to python-setuptools

* Thu Nov 23 2017 Aleksei Nikiforov <darktemplar@altlinux.org> 0.11.0-alt1
- Updated to upstream version 0.11.0.

* Wed Jan 11 2017 Igor Vlasenko <viy@altlinux.ru> 0.10.2-alt1
- automated PyPI update

* Sun Mar 13 2016 Ivan Zakharyaschev <imz@altlinux.org> 0.9.1-alt1.git20150118.1
- (NMU) rebuild with rpm-build-python3-0.1.9
  (for common python3/site-packages/ and auto python3.3-ABI dep when needed)

* Mon Jan 19 2015 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.9.1-alt1.git20150118
- Version 0.9.1

* Fri Nov 07 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 0.9.0-alt1.git20140727
- Initial build for Sisyphus

