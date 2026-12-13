%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%def_with check

Name: codac
Version: 2.2.0
Release: alt1

Summary: Catalog Of Domains And Contractors (CODAC) C++/Python/Matlab library
License: GPL-3.0-or-later AND LGPL-3.0-or-later
Group: Development/Other
Url: https://github.com/codac-team/codac

Source: %name-%version.tar

ExclusiveArch: x86_64

# mkdir build; cmake -B build/ ; cmake --build build/ ; git add _deps
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-build-python3

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: python3-devel
BuildRequires: pybind11-devel
BuildRequires: /usr/bin/doxygen
BuildRequires: ibex-lib-devel
BuildRequires: python3-devel
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel

%if_with check
BuildRequires: catch-devel
BuildRequires: ctest
BuildRequires: python3(numpy)
%endif

%filter_from_requires /python3(codac._core._sympy)/d
%filter_from_requires /python3(codac2_tests_predefined_tubes)/d

%description
Codac (Catalog Of Domains And Contractors) is a C++/Python/Matlab
library providing tools for interval computations and constraint
programming over real numbers, trajectories and sets.
It has numerous applications in parameter estimation, guaranteed
integration, robot localization, and provides reliable outputs.

%package -n lib%{name}-devel
Summary: %{name} development files
Group: Development/C++

%description -n lib%{name}-devel
Development files for %name.

%package -n python3-module-codac
Summary: Python bindings for Codac
Group: Development/Python

%description -n python3-module-codac
This package contains Python bindings for Codac.

%prep
%setup
%patch -p1

%build
%cmake \
       -DVERSION=%version \
       -Wno-author -Wno-deprecated \
       -DWITH_PYTHON=ON \
       -DPYBIND11_FINDPYTHON=OFF \
       -DPYTHON_EXECUTABLE=%__python3 \
       -DCMAKE_BUILD_TYPE=RelWithDebInfo \
       -DCMAKE_CXX_FLAGS="-I%_includedir/python%{_python3_version} -I%_includedir/pybind11 -fPIC" \
%if_with check
       -DENABLE_FIND_PACKAGE_CATCH2=ON \
       -DBUILD_TESTS=ON
%else
       -DBUILD_TESTS=OFF
%endif

%cmake_build
%cmake_build -t pip_package

%install
%cmake_install
%pyproject_install %_cmake__builddir/codac-*.whl

%check
export PYTHONPATH=%buildroot%python3_sitelibdir
%ctest -E codac2_tests_core_domains_interval_IntervalMatrix_py

%files -n lib%{name}-devel
%doc COPYING COPYING.LESSER README.md
%_includedir/codac
%dir %_includedir/codac-core
%_includedir/codac-core/codac*.h
%dir %_includedir/codac-graphics
%_includedir/codac-graphics/codac*.h
%_includedir/codac-graphics/vibes.h
%dir %_includedir/codac-unsupported
%_includedir/codac-unsupported/codac-unsupported.h
%_includedir/codac-unsupported/codac2_unsupported_empty.h
%dir %_includedir/codac-sympy
%_includedir/codac-sympy/codac-sympy.h
%_includedir/codac-sympy/codac2_sympy.h
%_datadir/codac/cmake/codac-config.cmake
%_datadir/pkgconfig/codac.pc
%exclude %_includedir/codac-eigen/Eigen
%exclude %_includedir/codac-eigen/unsupported
%exclude /usr/lib/libcodac-core.a
%exclude /usr/lib/libcodac-graphics.a
%exclude /usr/lib/libcodac-sympy.a
%exclude /usr/lib/libcodac-unsupported.a

%files -n python3-module-codac
%python3_sitelibdir/%name
%python3_sitelibdir/%{pyproject_distinfo %name}

%changelog
* Sun Dec 13 2026 Nikolay Strelkov <snk@altlinux.org> 2.2.0-alt1
- New version 2.2.0.

* Sun Nov 29 2026 Nikolay Strelkov <snk@altlinux.org> 2.1.2-alt1
- Initial build for Sisyphus
