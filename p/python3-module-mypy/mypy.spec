%define _unpackaged_files_terminate_build 1
%define pypi_name mypy
%define mod_name %pypi_name
%def_with check

# mypyc doesn't work on 32bit arches
# https://github.com/mypyc/mypyc/issues/760
%ifarch %ix86 armh
%def_without mypyc
%else
%def_with mypyc
%endif

Name: python3-module-%pypi_name
Version: 2.4.1
Release: alt2
Summary: Optional static typing for Python
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/mypy/
VCS: https://github.com/python/mypy
Source: %name-%version.tar
Patch0: %name-%version-alt.patch
%pyproject_configure_without_autodiscovery
%pyproject_configure_with_build_filter types-
%pyproject_configure_with_check_deps pip_reqfile test-requirements.in
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
%if_with check
BuildRequires: /proc
BuildRequires: gcc-c++
# required for mypy/test/testpep561.py
BuildRequires: python3-module-hatchling
BuildRequires: python3-module-editables
# subpackaged in alt
BuildRequires: python3-test
%endif
# Needed to generate the man pages
BuildRequires: help2man

%description
Mypy is an optional static type checker for Python that aims to combine the
benefits of dynamic (or "duck") typing and static typing. Mypy combines the
expressive power and convenience of Python with a powerful type system and
compile-time type checking. Mypy type checks standard Python programs; run them
using any Python VM with basically no runtime overhead.

%if_with mypyc
%package -n python3-module-mypyc
Summary: Mypy to Python C Extension Compiler
Group: Development/Python3
# manually manage runtime dependencies with metadata
AutoReq: yes, nopython3
Requires: python3-module-%pypi_name = %EVR
Requires: python3-dev

%description -n python3-module-mypyc
Mypyc is a compiler that compiles mypy-annotated, statically typed Python
modules into CPython C extensions. Currently our primary focus is on making
mypy faster through compilation -- the default mypy wheels are compiled with
mypyc. Compiled mypy is about 4x faster than without compilation.
%endif

%prep
%setup
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%if "%python3_sitelibdir" != "%python3_sitelibdir_noarch"
    mkdir -p %buildroot%python3_sitelibdir
    mv %buildroot%python3_sitelibdir_noarch/* %buildroot%python3_sitelibdir/
%endif

mv %buildroot%python3_sitelibdir/%mod_name/{typeshed,mypy_typeshed}
ln -sr %buildroot%python3_sitelibdir/%mod_name/{mypy_typeshed,typeshed}

# Generate man pages
mkdir -p %buildroot%_man1dir

PYTHONPATH=%buildroot%python3_sitelibdir \
    help2man --no-info --version-string 'mypy %version-dev' \
        --no-discard-stderr -o %buildroot%_man1dir/mypy.1 \
        %buildroot%_bindir/mypy

PYTHONPATH=%buildroot%python3_sitelibdir \
    help2man --no-info --version-string 'mypy stubgen %version-dev' \
        --no-discard-stderr -o %buildroot%_man1dir/stubgen.1 \
        %buildroot%_bindir/stubgen

# don't package tests
rm -r %buildroot%python3_sitelibdir/%mod_name/test/
rm -r %buildroot%python3_sitelibdir/mypyc/test/

%if_without mypyc
rm %buildroot%_bindir/mypyc
rm -r %buildroot%python3_sitelibdir/mypyc/
%endif

%check
# override auto mode, mypy tests fail on girar's i586 and aarch64 for unknown
# reason, can't reproduce locally
export PYTEST_XDIST_AUTO_NUM_WORKERS=4
# https://github.com/mypyc/mypyc/issues/760
%ifarch %ix86 armh
%define pytest_args --ignore mypyc/test
%endif
# https://github.com/python/mypy/issues/18610
# disable CPython assertions
export CFLAGS="${CFLAGS:-%optflags} -DNDEBUG"
%pyproject_run_pytest -ra %{?pytest_args}

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/
%_bindir/mypy
%_bindir/dmypy
%_bindir/stubgen
%_bindir/stubtest
%_man1dir/mypy.1*
%_man1dir/stubgen.1*

%if_with mypyc
%files -n python3-module-mypyc
%python3_sitelibdir/mypyc/
%_bindir/mypyc
%endif

%changelog
* Mon Nov 23 2026 Stanislav Levin <slev@altlinux.org> 2.4.1-alt2
- Resynced deps to get Python requirement.

* Mon Nov 02 2026 Stanislav Levin <slev@altlinux.org> 2.4.1-alt1
- 2.4.0 -> 2.4.1

* Fri Oct 02 2026 Stanislav Levin <slev@altlinux.org> 2.4.0-alt1
- 2.3.1 -> 2.4.0

* Thu Aug 27 2026 Stanislav Levin <slev@altlinux.org> 2.3.1-alt1
- 2.3.0 -> 2.3.1

* Wed Jul 29 2026 Stanislav Levin <slev@altlinux.org> 2.3.0-alt1
- 2.2.0 -> 2.3.0

* Thu Jul 09 2026 Stanislav Levin <slev@altlinux.org> 2.2.0-alt1
- 2.0.0 -> 2.2.0

* Thu May 07 2026 Stanislav Levin <slev@altlinux.org> 2.0.0-alt1
- 1.20.2 -> 2.0.0.

* Thu Apr 23 2026 Stanislav Levin <slev@altlinux.org> 1.20.2-alt1
- 1.20.1 -> 1.20.2.

* Mon Apr 13 2026 Stanislav Levin <slev@altlinux.org> 1.20.1-alt1
- 1.20.0 -> 1.20.1.

* Wed Apr 01 2026 Stanislav Levin <slev@altlinux.org> 1.20.0-alt1
- 1.19.1 -> 1.20.0.

* Mon Dec 15 2025 Stanislav Levin <slev@altlinux.org> 1.19.1-alt1
- 1.19.0 -> 1.19.1.

* Mon Dec 01 2025 Stanislav Levin <slev@altlinux.org> 1.19.0-alt1
- 1.18.1 -> 1.19.0.

* Fri Sep 12 2025 Stanislav Levin <slev@altlinux.org> 1.18.1-alt1
- 1.17.1 -> 1.18.1.

* Fri Aug 01 2025 Stanislav Levin <slev@altlinux.org> 1.17.1-alt1
- 1.17.0 -> 1.17.1.

* Tue Jul 15 2025 Stanislav Levin <slev@altlinux.org> 1.17.0-alt1
- 1.16.1 -> 1.17.0.

* Tue Jun 17 2025 Stanislav Levin <slev@altlinux.org> 1.16.1-alt1
- 1.16.0 -> 1.16.1.

* Fri May 30 2025 Stanislav Levin <slev@altlinux.org> 1.16.0-alt1
- 1.15.0 -> 1.16.0.

* Thu May 15 2025 Stanislav Levin <slev@altlinux.org> 1.15.0-alt2
- fixed FTBFS (typing_extensions 4.13).

* Wed Feb 05 2025 Stanislav Levin <slev@altlinux.org> 1.15.0-alt1
- 1.14.1 -> 1.15.0.

* Fri Jan 10 2025 Stanislav Levin <slev@altlinux.org> 1.14.1-alt1
- 1.14.0 -> 1.14.1.

* Mon Dec 23 2024 Stanislav Levin <slev@altlinux.org> 1.14.0-alt1
- 1.13.0 -> 1.14.0.

* Wed Oct 30 2024 Grigory Ustinov <grenka@altlinux.org> 1.13.0-alt2
- Fixed building scheme for backport to stable branches.

* Wed Oct 23 2024 Stanislav Levin <slev@altlinux.org> 1.13.0-alt1
- 1.12.1 -> 1.13.0.

* Mon Oct 21 2024 Stanislav Levin <slev@altlinux.org> 1.12.1-alt1
- 1.12.0 -> 1.12.1.

* Tue Oct 15 2024 Stanislav Levin <slev@altlinux.org> 1.12.0-alt1
- 1.11.2 -> 1.12.0.

* Tue Sep 03 2024 Stanislav Levin <slev@altlinux.org> 1.11.2-alt1
- 1.11.1 -> 1.11.2.

* Wed Jul 31 2024 Stanislav Levin <slev@altlinux.org> 1.11.1-alt1
- 1.11.0 -> 1.11.1.

* Mon Jul 22 2024 Stanislav Levin <slev@altlinux.org> 1.11.0-alt1
- 1.10.1 -> 1.11.0.

* Tue Jun 25 2024 Stanislav Levin <slev@altlinux.org> 1.10.1-alt1
- 1.10.0 -> 1.10.1.

* Thu Apr 25 2024 Stanislav Levin <slev@altlinux.org> 1.10.0-alt1
- 1.9.0 -> 1.10.0.

* Mon Mar 18 2024 Stanislav Levin <slev@altlinux.org> 1.9.0-alt2
- Fixed FTBFS (hatchling 1.22.0).

* Mon Mar 11 2024 Stanislav Levin <slev@altlinux.org> 1.9.0-alt1
- 1.8.0 -> 1.9.0.

* Thu Feb 29 2024 Stanislav Levin <slev@altlinux.org> 1.8.0-alt3
- Fixed FTBFS (typing_extensions 4.10.0).

* Tue Feb 20 2024 Stanislav Levin <slev@altlinux.org> 1.8.0-alt2
- Fixed FTBFS (hatchling 1.21.0).

* Fri Dec 22 2023 Stanislav Levin <slev@altlinux.org> 1.8.0-alt1
- 1.7.1 -> 1.8.0.

* Fri Dec 08 2023 Stanislav Levin <slev@altlinux.org> 1.7.1-alt1
- 1.7.0 -> 1.7.1.

* Tue Nov 14 2023 Stanislav Levin <slev@altlinux.org> 1.7.0-alt1
- 1.6.1 -> 1.7.0.

* Fri Oct 27 2023 Stanislav Levin <slev@altlinux.org> 1.6.1-alt1
- 1.5.1 -> 1.6.1.

* Thu Aug 17 2023 Stanislav Levin <slev@altlinux.org> 1.5.1-alt1
- 1.5.0 -> 1.5.1.

* Fri Aug 11 2023 Stanislav Levin <slev@altlinux.org> 1.5.0-alt1
- 1.4.1 -> 1.5.0.

* Fri Jul 21 2023 Stanislav Levin <slev@altlinux.org> 1.4.1-alt1
- 1.3.0 -> 1.4.1.

* Thu Jun 15 2023 Stanislav Levin <slev@altlinux.org> 1.3.0-alt2
- Fixed FTBFS (typing-extensions 4.6.3).

* Thu May 11 2023 Stanislav Levin <slev@altlinux.org> 1.3.0-alt1
- 1.2.0 -> 1.3.0.

* Tue Apr 25 2023 Stanislav Levin <slev@altlinux.org> 1.2.0-alt1
- 1.1.1 -> 1.2.0.

* Tue Mar 07 2023 Stanislav Levin <slev@altlinux.org> 1.1.1-alt1
- 1.0.1 -> 1.1.1.

* Tue Feb 21 2023 Stanislav Levin <slev@altlinux.org> 1.0.1-alt1
- 0.991 -> 1.0.1.

* Tue Nov 15 2022 Stanislav Levin <slev@altlinux.org> 0.991-alt1
- 0.990 -> 0.991.

* Wed Nov 09 2022 Stanislav Levin <slev@altlinux.org> 0.990-alt1
- 0.982 -> 0.990.

* Tue Oct 04 2022 Stanislav Levin <slev@altlinux.org> 0.982-alt1
- 0.981 -> 0.982.

* Tue Sep 27 2022 Stanislav Levin <slev@altlinux.org> 0.981-alt1
- 0.971 -> 0.981.

* Fri Sep 23 2022 Stanislav Levin <slev@altlinux.org> 0.971-alt2
- Removed build dependency on nonexistent typeshed.

* Thu Aug 18 2022 Stanislav Levin <slev@altlinux.org> 0.971-alt1
- 0.942 -> 0.971.

* Fri Mar 25 2022 Stanislav Levin <slev@altlinux.org> 0.942-alt1
- 0.931 -> 0.942.

* Thu Mar 03 2022 Stanislav Levin <slev@altlinux.org> 0.931-alt2
- Fixed FTBFS (pytest-xdist 2.5.0).

* Wed Jan 26 2022 Stanislav Levin <slev@altlinux.org> 0.931-alt1
- 0.910 -> 0.931.

* Wed Oct 20 2021 Stanislav Levin <slev@altlinux.org> 0.910-alt2
- Fixed FTBFS (pip 21.3).

* Wed Jun 23 2021 Stanislav Levin <slev@altlinux.org> 0.910-alt1
- 0.812 -> 0.910.

* Thu May 20 2021 Fr. Br. George <george@altlinux.ru> 0.812-alt2
- Fix tempfile.TemporaryDirectory() naming in tests

* Tue Mar 23 2021 Stanislav Levin <slev@altlinux.org> 0.812-alt1
- 0.790 -> 0.812.

* Wed Oct 28 2020 Stanislav Levin <slev@altlinux.org> 0.790-alt2
- Fixed FTBFS(virtualenv 20.1.0).

* Wed Oct 14 2020 Stanislav Levin <slev@altlinux.org> 0.790-alt1
- 0.782 -> 0.790.

* Tue Sep 15 2020 Stanislav Levin <slev@altlinux.org> 0.782-alt1
- 0.701 -> 0.782.

* Wed Apr 24 2019 Grigory Ustinov <grenka@altlinux.org> 0.701-alt1
- Initial build for Sisyphus
