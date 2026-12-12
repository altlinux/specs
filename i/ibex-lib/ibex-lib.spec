%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects -fPIC}

%def_with check

Name: ibex-lib
Version: 2.9.1
Release: alt1

Summary: C++ library for constraint processing over real numbers
License: LGPL-3.0-or-later
Group: Sciences/Mathematics
Url: https://github.com/ibex-team/ibex-lib

Source: %name-%version.tar

ExclusiveArch: x86_64

BuildRequires(pre): rpm-macros-cmake

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: flex

%if_with check
BuildRequires: pkgconfig(cppunit)
BuildRequires: ctest
%endif

%description
IBEX is a C++ library for constraint processing over real numbers.

It provides reliable algorithms for handling non-linear constraints.
In particular, roundoff errors are also taken into account. It is based
on interval arithmetic.

The main feature of Ibex is its ability to build strategies declaratively
through the contractor programming paradigm. It can also be used as
a black-box solver.

Two emblematic problems that can be addressed are:

- System solving. A guaranteed enclosure for each solution of a system
  of (nonlinear) equations is calculated.
- Global optimization. A global minimizer of some function under
  non-linear constraints is calculated with guaranteed bounds on the
  objective minimum.

%package tools
Summary: %name tools
Group: Sciences/Mathematics
%description tools
Binary executable tools from %name package - ibexopt and ibexsolve.

%package devel
Summary: %name development files
Group: Development/C++

%description devel
Development files for %name.

%prep
%setup

%build
%cmake
%cmake_build

%install
%cmake_install

%check
%cmake_build -t check

%files tools
%_bindir/ibexopt
%_bindir/ibexsolve

%files devel
%doc COPYING.LESSER LICENSE README.md
%_includedir/ibex.h
%_includedir/ibex/3rd
%dir %_includedir/ibex
%_includedir/ibex/ibex_*.h
%_includedir/ibex/ibex_IntervalLibWrapper.inl
%dir %_datadir/ibex
%dir %_datadir/ibex/cmake
%dir %_datadir/ibex/cmake/cmake.utils
%_datadir/ibex/cmake/cmake.utils/FindCppUnit.cmake
%_datadir/ibex/cmake/cmake.utils/ibex-dev-utils.cmake
%_datadir/ibex/cmake/ibex-config-version.cmake
%_datadir/ibex/cmake/ibex-config.cmake
%_datadir/ibex/cmake/ibex-targets-release.cmake
%_datadir/ibex/cmake/ibex-targets.cmake
%_datadir/pkgconfig/ibex.pc
/usr/lib/ibex/3rd/libgaol.a
/usr/lib/ibex/3rd/libultim.a
/usr/lib/libibex.a

%changelog
* Sun Dec 06 2026 Nikolay Strelkov <snk@altlinux.org> 2.9.1-alt1
- Initial build for Sisyphus
