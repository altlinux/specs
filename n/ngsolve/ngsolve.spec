%define _unpackaged_files_terminate_build 1

%def_without shared_togl
%def_without unittests

Name: ngsolve
Version: 6.2.2608
Release: alt1
Summary: NGSolve Finite Element Library
License: LGPL-2.1
Group: Sciences/Mathematics
Url: https://github.com/NGSolve/ngsolve

ExclusiveArch: x86_64

VCS: https://github.com/NGSolve/ngsolve.git
Source: %name-%version.tar

Patch1: %name-alt-version-detection.patch
Patch2: %name-alt-return-type.patch
Patch3: %name-6.2.2608-alt-link-ngbla-ngstd.patch
Patch4: %name-6.2.2608-alt-install-metal-wrapper-conditionally.patch

BuildRequires(pre): rpm-build-python3
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: OCE-devel
BuildRequires: libXmu-devel
BuildRequires: libavformat-devel
BuildRequires: libjpeg-devel
BuildRequires: liblapack-devel
BuildRequires: libswscale-devel
BuildRequires: pybind11-devel
BuildRequires: python3-devel
BuildRequires: libnetgen-devel
BuildRequires: netgen
BuildRequires: python3-module-netgen
%if_with shared_togl
BuildRequires: tcl-togl-devel
%endif

%add_python3_req_skip netgen.webgui ngsolve._ngscuda petsc4py.PETSc webgui_jupyter_widgets webgui_jupyter_widgets.widget

%define base_description \
NGSolve is a general purpose Finite Element Library on top of Netgen. \
With the basic library one can solve heat flow equations, Maxwell \
equations, and solid mechanical problems. Several add-ons are available \
for particular application classes.

%description %base_description

%package -n lib%name
Summary: Shared libraries of NGSolve
Group: System/Libraries
%py_provides ngslib

%description -n lib%name %base_description

This package contains shared libraries of NGSolve.

%package -n lib%name-devel
Summary: Development files of NGSolve
Group: Development/C++
Requires: lib%name = %EVR

%description -n lib%name-devel %base_description

This package contains development files of NGSolve.

%package -n python3-module-%name
Summary: Python module of NGSolve
Group: Development/Python
Requires: lib%name = %EVR
Provides: python3(ngsolve.bla) python3(ngsolve.comp) python3(ngsolve.fem) python3(ngsolve.la) python3(ngsolve.ngstd) python3(ngsolve.solve)
Conflicts: python3-module-%name-openmpi

%description -n python3-module-%name %base_description

This package contains Python module of NGSolve.

%package demos
Summary: Demos for NGSolve
Group: Development/Documentation
Requires: lib%name = %EVR
%add_python_req_skip fem

%description demos %base_description

This package contains demos for NGSolve.

%prep
%setup
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1

echo -n v%version > version.txt

%build
%add_optflags -fno-strict-aliasing -Wno-sign-compare -Wno-maybe-uninitialized -Wno-literal-suffix -Wno-error=return-type

%cmake \
	-DNGSOLVE_INSTALL_DIR_CMAKE=%_prefix \
	-DUSE_SUPERBUILD=OFF \
	-DUSE_MPI=OFF \
	-DUSE_LAPACK=ON \
	-DUSE_VT=OFF \
	-DUSE_MKL=OFF \
	-DUSE_HYPRE=OFF \
	-DUSE_MUMPS=OFF \
	-DUSE_PARDISO=OFF \
	-DUSE_UMFPACK=OFF \
	-DINTEL_MIC=OFF \
	-DUSE_VTUNE=OFF \
	-DUSE_NUMA=OFF \
	-DUSE_CCACHE=OFF \
	-DINSTALL_DEPENDENCIES=OFF \
%if_with unittests
	-DENABLE_UNIT_TESTS=ON \
%endif
	%nil

%cmake_build

%install
%cmakeinstall_std

sed -i "s|/usr/bin/bash|/bin/bash|" %buildroot%_bindir/ngscxx
sed -i "s|/usr/bin/bash|/bin/bash|" %buildroot%_bindir/ngsld

%files
%_bindir/ngsolve.tcl

%files -n lib%name
%_libdir/*.so

%files -n lib%name-devel
%_libdir/cmake/%name
%_includedir/*

%files demos
%_bindir/*
%exclude %_bindir/ngsolve.tcl

%files -n python3-module-%name
%python3_sitelibdir/%name
%python3_sitelibdir/%name-py3.egg-info

%changelog
* Sat Dec 05 2026 Anton Farygin <rider@altlinux.org> 6.2.2608-alt1
- 6.2.2606 -> 6.2.2608
- fixed libngbla linkage against libngstd
- removed obsolete PDE tutorial directory from the file list
- excluded the Metal Python wrapper from builds without Metal support

* Thu Jul 16 2026 Anton Farygin <rider@altlinux.org> 6.2.2606-alt1
- 6.2.2605 -> 6.2.2606

* Sun Jun 21 2026 Anton Farygin <rider@altlinux.org> 6.2.2605-alt1
- 6.2.2604 -> 6.2.2605
- excluded optional webgui and CUDA wrapper imports from python3 autorequires

* Fri May 01 2026 Anton Farygin <rider@altlinux.org> 6.2.2604-alt1
- 6.2.2603 -> 6.2.2604

* Fri Apr 10 2026 Anton Farygin <rider@altlinux.org> 6.2.2603-alt1
- 6.2.2602 -> 6.2.2603

* Thu Apr 02 2026 Anton Farygin <rider@altlinux.org> 6.2.2602-alt1
- 6.2.2406 -> 6.2.2602

* Thu Apr 02 2026 Anton Farygin <rider@altlinux.org> 6.2.2406-alt2
- fixed build with pybind11 3.0

* Mon Jan 20 2025 Leonid Znamenok <respublica@altlinux.org> 6.2.2406-alt1
- NMU: new version for netgen 6.2.2406

* Wed Jul 12 2023 Andrey Cherepanov <cas@altlinux.org> 6.2.2304-alt1
- NMU: new version for netgen 6.2.2303

* Sat Jul 23 2022 Andrey Cherepanov <cas@altlinux.org> 6.2.2202-alt1
- NMU: New version for opencascade 7.6

* Thu Jul 15 2021 Andrey Cherepanov <cas@altlinux.org> 6.2.2104-alt1
- New version

* Tue Jun 15 2021 Aleksei Nikiforov <darktemplar@altlinux.org> 6.2.2103-alt1
- Updated to upstream version 6.2.2103 (Closes: #40024).
- Cleaned up spec.

* Tue May 12 2020 Nikolai Kostrigin <nickel@altlinux.org> 6.2.2004-alt1
- New version

* Thu Jan 23 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 6.2.1910-alt1
- Updated to new version (Closes: #37907)

* Fri Mar 15 2019 Nikolai Kostrigin <nickel@altlinux.org> 6.2.1810-alt1
- New version
  + Fix build with gcc8 [-Werror=return-type]

* Mon Oct 08 2018 Nikolai Kostrigin <nickel@altlinux.org> 6.2.1808-alt1
- New version
- Remove %%ubt
- Change default *.cmake config files path to %%_libdir/cmake

* Sat Jun 09 2018 Nikolai Kostrigin <nickel@altlinux.org> 6.2-alt1.1804
- New version

* Tue Jun 05 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 6.1-alt1.dev.git20150323.qa1.3
- NMU: rebuilt with boost-1.67.0.

* Sat Mar 25 2017 Vladimir D. Seleznev <vseleznv@altlinux.org> 6.1-alt1.dev.git20150323.qa1.2
- Rebuilt against Tcl/Tk 8.6
- Fixed build:
  + BR: openmpi-devel -> openmpi-compat-devel
  + BR: + libnuma-devel

* Tue Jun 07 2016 Ivan Zakharyaschev <imz@altlinux.org> 6.1-alt1.dev.git20150323.qa1.1
- (AUTO) subst_x86_64.

* Fri Apr 08 2016 Dmitry V. Levin (QA) <qa_ldv@altlinux.org> 6.1-alt1.dev.git20150323.qa1
- NMU: rebuilt with rebuilt netgen.

* Fri Mar 27 2015 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 6.1-alt1.dev.git20150323
- Version 6.1-dev
- Added Python module

* Mon Jul 07 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 5.3-alt1.svn20140704
- New snapshot

* Fri Jun 20 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 5.3-alt1.svn20140618
- Version 5.3

* Wed Nov 06 2013 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 5.1-alt3
- Fixed build

* Thu Sep 12 2013 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 5.1-alt2
- 5.1 released

* Wed Feb 06 2013 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 5.1-alt1.svn20130203
- Version 5.1

* Wed Aug 22 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 5.0-alt1.svn20120821
- Version 5.0

* Sun Aug 12 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 4.9.14-alt5.svn20120228
- Built with OpenBLAS instead of GotoBLAS2

* Tue Jun 26 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 4.9.14-alt4.svn20120228
- Rebuilt with OpenMPI 1.6

* Mon May 21 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 4.9.14-alt3.svn20120228
- Fixed build

* Thu Mar 01 2012 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 4.9.14-alt2.svn20120228
- New snapshot

* Tue Dec 20 2011 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 4.9.14-alt2.svn20111116
- Moved non-versioned libraries from lib%name-devel into lib%name

* Tue Dec 20 2011 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 4.9.14-alt1.svn20111116
- Initial build for Sisyphus
