%define _unpackaged_files_terminate_build 1
%define oname mozfile

Name: python3-module-%oname
Version: 3.1.0
Release: alt1

Summary: Library of file utilities for use in Mozilla testing
License: MPL-2.0
Group: Development/Python3
Url: https://pypi.python.org/pypi/mozfile/

Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel

%py3_provides %oname

%description
Library of file utilities for use in Mozilla testing.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc PKG-INFO
%python3_sitelibdir/%oname
%python3_sitelibdir/%oname-%version.dist-info


%changelog
* Mon Nov 30 2026 Anton Vyatkin <toni@altlinux.org> 3.1.0-alt1
- new version 3.1.0

* Thu Mar 02 2023 Anton Vyatkin <toni@altlinux.org> 3.0.0-alt1
- new version 3.0.0

* Tue Jan 21 2020 Andrey Bychkov <mrdrew@altlinux.org> 1.2-alt2
- Porting on python3.

* Fri Feb 02 2018 Stanislav Levin <slev@altlinux.org> 1.2-alt1.1
- (NMU) Fix Requires and BuildRequires to python-setuptools

* Wed Jan 11 2017 Igor Vlasenko <viy@altlinux.ru> 1.2-alt1
- automated PyPI update

* Tue Dec 16 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 1.1-alt1
- Initial build for Sisyphus

