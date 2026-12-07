%define pypi_name rapidfuzz

%ifarch %ix86
%def_disable check
%else
%def_enable check
%endif

Name: python3-module-%pypi_name
Version: 3.14.7
Release: alt1

Summary: Fast string Python 3 matching library for Python and C++
Group: Development/Python3
License: MIT
Url: http://pypi.python.org/pypi/%pypi_name

Vcs: https://github.com/maxbachmann/RapidFuzz.git

Source: https://pypi.io/packages/source/r/%pypi_name/%pypi_name-%version.tar.gz

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-devel python3(wheel) python3(scikit_build_core)
# for extern taskflow/rapidfuzz
BuildRequires: python3(skbuild) cmake gcc-c++ ninja-build
%{?_enable_check:BuildRequires: /proc python3(pytest) python3(mypy) python3(pylint)
BuildRequires: python3(hypothesis) python3(pandas.testing)}

%add_python3_req_skip PyInstaller

%description
RapidFuzz is a fast string matching library for Python and C++, which is
using the string similarity calculations from FuzzyWuzzy.


%prep
%setup -n %pypi_name-%version

%build
%pyproject_build

%install
%pyproject_install

%check
export PYTHONPATH=%buildroot%python3_sitelibdir
py.test3

%files
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}
%doc README.md


%changelog
* Mon Dec 07 2026 Yuri N. Sedunov <aris@altlinux.org> 3.14.7-alt1
- 3.14.7

* Mon Sep 07 2026 Yuri N. Sedunov <aris@altlinux.org> 3.14.6-alt1
- 3.14.6

* Tue Apr 07 2026 Yuri N. Sedunov <aris@altlinux.org> 3.14.5-alt1
- 3.14.5

* Sun Nov 02 2025 Yuri N. Sedunov <aris@altlinux.org> 3.14.3-alt1
- 3.14.3

* Fri Oct 31 2025 Yuri N. Sedunov <aris@altlinux.org> 3.14.2-alt1
- 3.14.2

* Tue Sep 09 2025 Yuri N. Sedunov <aris@altlinux.org> 3.14.1-alt1
- 3.14.1

* Thu Aug 28 2025 Yuri N. Sedunov <aris@altlinux.org> 3.14.0-alt1
- 3.14.0

* Sat Apr 05 2025 Yuri N. Sedunov <aris@altlinux.org> 3.13.0-alt1
- 3.13.0

* Mon Mar 03 2025 Yuri N. Sedunov <aris@altlinux.org> 3.12.2-alt1
- 3.12.2

* Fri Jan 31 2025 Yuri N. Sedunov <aris@altlinux.org> 3.12.1-alt1
- 3.12.1

* Wed Dec 18 2024 Yuri N. Sedunov <aris@altlinux.org> 3.11.0-alt1
- 3.11.0

* Fri Oct 25 2024 Yuri N. Sedunov <aris@altlinux.org> 3.10.1-alt1
- 3.10.1

* Tue Sep 24 2024 Yuri N. Sedunov <aris@altlinux.org> 3.10.0-alt1
- 3.10.0

* Tue Sep 03 2024 Yuri N. Sedunov <aris@altlinux.org> 3.9.7-alt1
- 3.9.7

* Wed Aug 07 2024 Yuri N. Sedunov <aris@altlinux.org> 3.9.6-alt1
- 3.9.6

* Tue Jul 30 2024 Yuri N. Sedunov <aris@altlinux.org> 3.9.5-alt1
- 3.9.5

* Wed Jul 03 2024 Yuri N. Sedunov <aris@altlinux.org> 3.9.4-alt1
- 3.9.4

* Wed Jun 19 2024 Yuri N. Sedunov <aris@altlinux.org> 3.9.3-alt1
- 3.9.3

* Mon May 20 2024 Yuri N. Sedunov <aris@altlinux.org> 3.9.1-alt1
- 3.9.1

* Tue May 14 2024 Yuri N. Sedunov <aris@altlinux.org> 3.9.0-alt1
- 3.9.0

* Mon Apr 08 2024 Yuri N. Sedunov <aris@altlinux.org> 3.8.1-alt1
- 3.8.1

* Sun Apr 07 2024 Yuri N. Sedunov <aris@altlinux.org> 3.8.0-alt1
- 3.8.0

* Mon Mar 25 2024 Yuri N. Sedunov <aris@altlinux.org> 3.7.0-alt1
- 3.7.0

* Wed Mar 06 2024 Yuri N. Sedunov <aris@altlinux.org> 3.6.2-alt1
- 3.6.2

* Thu Jan 11 2024 Yuri N. Sedunov <aris@altlinux.org> 3.6.1-alt1
- 3.6.1

* Sun Nov 12 2023 Yuri N. Sedunov <aris@altlinux.org> 3.5.2-alt1
- 3.5.2

* Fri Jul 21 2023 Yuri N. Sedunov <aris@altlinux.org> 3.1.2-alt1
- 3.1.2

* Wed Jun 07 2023 Yuri N. Sedunov <aris@altlinux.org> 3.1.1-alt1
- 3.1.1

* Mon Jun 05 2023 Yuri N. Sedunov <aris@altlinux.org> 3.1.0-alt1
- 3.1.0

* Mon Apr 17 2023 Yuri N. Sedunov <aris@altlinux.org> 3.0.0-alt1
- 3.0.0

* Tue Apr 11 2023 Yuri N. Sedunov <aris@altlinux.org> 2.15.1-alt1
- 2.15.1

* Sun Dec 04 2022 Yuri N. Sedunov <aris@altlinux.org> 2.13.3-alt1
- 2.13.3

* Wed Nov 23 2022 Yuri N. Sedunov <aris@altlinux.org> 2.13.2-alt1
- first build for Sisyphus


