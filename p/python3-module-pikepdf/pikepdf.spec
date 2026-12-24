%def_with check
# No module autoapi
%def_without docs

%define tomli %(%__python3 -c 'import sys;print(int(sys.version_info < (3, 11)))')

Name: python3-module-pikepdf
Version: 10.18.5
Release: alt1
License: MPL-2.0
Summary: A Python library for reading and writing PDF files
Group: Development/Python

Url: https://github.com/pikepdf/pikepdf
Source: %name-%version.tar

Requires: libpoppler-gir

BuildRequires: gcc-c++ rpm-build-cmake libqpdf-devel jbig2dec

BuildRequires(pre): rpm-build-python3

# build backend and its deps
BuildRequires: python3(scikit_build_core)
BuildRequires: python3(nanobind)
BuildRequires: python3(lxml)

%if_with docs
BuildRequires: ctags python3-module-sphinx-issues python3-module-sphinx_design python3-module-sphinx_rtd_theme python3-module-sphinxcontrib python3-module-sphinxcontrib-applehelp python3-module-sphinxcontrib-devhelp python3-module-sphinxcontrib-htmlhelp python3-module-sphinxcontrib-qthelp python3-module-sphinxcontrib-serializinghtml python3-module-Pillow
%endif

%if_with check
# deps
BuildRequires: python3(PIL)
BuildRequires: python3(packaging)

BuildRequires: python3(pytest)
BuildRequires: python3(hypothesis)
BuildRequires: python3(psutil)
BuildRequires: python3(fontTools)
BuildRequires: python3(jsonschema)
BuildRequires: python3(referencing)
BuildRequires: /proc
%if %tomli
BuildRequires: python3(tomli)
%endif
%endif

%description
pikepdf is based on QPDF, a powerful PDF manipulation and repair library.
Python + QPDF = "py" + "qpdf" = "pyqpdf", which looks like a dyslexia test.
Say it out loud, and it sounds like "pikepdf".

%prep
%setup
# disable pytest-xdist (unstable results)
sed -i 's/-n auto//' pyproject.toml

# XXX don't want IPython as dependency
sed -i '/autodoc_mock_imports/s/\]/, "IPython"]/
/IPython.sphinxext/d
' docs/conf.py

# extra dependency, that not used in code
sed -i 's@"Deprecated", @@' pyproject.toml

%build
%pyproject_build

%install
%pyproject_install
%if_with docs
# docs build requires built C extension, but we can't control the path of build
# artifacts
PYTHONPATH="%buildroot%python3_sitelibdir" make SPHINXBUILD=sphinx-build-3 \
    -C docs html
%endif

%check
%ifarch armh
%define pytest_opts -k 'not test_build_instructions'
%endif
%tox_create_default_config
%tox_check_pyproject -- -vra %{?pytest_opts}

%files
%if_with docs
%doc docs/_build/html
%endif
%doc *.md
%python3_sitelibdir/pikepdf/
%python3_sitelibdir/%{pyproject_distinfo pikepdf}/

%changelog
* Tue Dec 22 2026 Vitaly Lipatov <lav@altlinux.ru> 10.18.5-alt1
- New version 10.18.5.
- Fix FTBFS with qpdf 12.4.3 (upstream PDF/A write model fix).

* Thu Nov 19 2026 Grigory Ustinov <grenka@altlinux.org> 10.18.2-alt1
- Automatically updated to 10.18.2.

* Mon Oct 12 2026 Vitaly Lipatov <lav@altlinux.ru> 10.17.0-alt1
- NMU: new version 10.17.0.
- Build with scikit-build-core and nanobind (upstream build system change).

* Fri Feb 06 2026 Grigory Ustinov <grenka@altlinux.org> 10.3.0-alt1
- Automatically updated to 10.3.0.

* Wed Jan 28 2026 Grigory Ustinov <grenka@altlinux.org> 10.2.0-alt1
- Automatically updated to 10.2.0.

* Tue Jun 24 2025 Grigory Ustinov <grenka@altlinux.org> 9.9.0-alt1
- Automatically updated to 9.9.0.

* Wed May 28 2025 Grigory Ustinov <grenka@altlinux.org> 9.8.1-alt1
- Automatically updated to 9.8.1.

* Mon Apr 21 2025 Grigory Ustinov <grenka@altlinux.org> 9.7.1-alt1
- Automatically updated to 9.7.1.

* Wed Apr 09 2025 Grigory Ustinov <grenka@altlinux.org> 9.7.0-alt1
- Automatically updated to 9.7.0.

* Wed Feb 26 2025 Grigory Ustinov <grenka@altlinux.org> 9.5.2-alt1
- Automatically updated to 9.5.2.

* Fri Feb 07 2025 Daniel Zagaynov <kotopesutility@altlinux.org> 9.4.1-alt1.1
- NMU: Remove useless BR to python3(deprecated) (thx @grenka).

* Thu Nov 14 2024 Grigory Ustinov <grenka@altlinux.org> 9.4.1-alt1
- NMU: Build new version.

* Fri Dec 01 2023 Fr. Br. George <george@altlinux.org> 8.7.1-alt1
- Autobuild version bump to 8.7.1

* Fri Jun 23 2023 Michael Shigorin <mike@altlinux.org> 6.2.1-alt3
- Fix build --without check

* Thu Nov 10 2022 Stanislav Levin <slev@altlinux.org> 6.2.1-alt2
- Fixed FTBFS (flit_core 3.7.1).

* Fri Oct 28 2022 Fr. Br. George <george@altlinux.org> 6.2.1-alt1
- Autobuild version bump to 6.2.1

* Wed Jun 15 2022 Fr. Br. George <george@altlinux.org> 5.1.5-alt1
- Autobuild version bump to 5.1.5

* Sun Apr 17 2022 Fr. Br. George <george@altlinux.org> 5.1.2-alt1
- Autobuild version bump to 5.1.2
- Switch to modern build scheme
- Introduce tests
- Introduce documentation (no IPython though)

* Sat Jun 19 2021 Fr. Br. George <george@altlinux.ru> 2.12.2-alt1
- Autobuild version bump to 2.12.2

* Wed Jan 13 2021 Fr. Br. George <george@altlinux.ru> 2.3.0-alt1
- Autobuild version bump to 2.3.0

* Tue Dec 29 2020 Fr. Br. George <george@altlinux.ru> 2.2.4-alt1
- Initial build for ALT

