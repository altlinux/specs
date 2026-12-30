%define _unpackaged_files_terminate_build 1

%define sover 2
%define bladerf_group bladerf
%define use_syslog 1

%def_with python3

Name: bladerf
Epoch: 1
Version: 2025.10
Release: alt1

Summary: SDR radio receiver
License: MIT AND LGPL-2.1-only AND GPL-2.0-only
Group: Communications
URL: https://nuand.com
VCS: https://github.com/Nuand/bladeRF

Source: %name-%version.tar
# gitmodules
Source1: bladeRF-fsk.tar
Source2: analogdevicesinc_no-OS.tar

# from openSUSE
Patch1: bladeRF-build-fix.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-macros-systemd
BuildRequires: rpm-build-cmake
BuildRequires: cmake >= 2.8.4
BuildRequires: doxygen
BuildRequires: gcc-c++
BuildRequires: help2man
BuildRequires: libcurl-devel
BuildRequires: libedit-devel
BuildRequires: libtecla-devel
BuildRequires: pkgconfig(libusb-1.0)
BuildRequires: pkgconfig(ncursesw)
BuildRequires: pkgconfig(udev)
%if_with python3
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools
%endif

Provides: lib%name = %EVR
Provides: %name-udev = %EVR

%description
The software for bladeRF USB 3.0 Superspeed Software Defined Radio.

%package -n lib%name-devel
Summary: Development files for libbladeRF
Group: Development/C
Requires: lib%name = %EVR

%description -n lib%name-devel
Libraries and header files for developing applications that want to make
use of libbladerf.

%package -n lib%name-doc
Summary: Documentation files for %name
Group: Documentation
BuildArch: noarch

%description -n lib%name-doc
%summary.

%if_with python3
%package -n python3-module-%name
Summary: CFFI-based Python 3 binding to lib%name
Group: Development/Python3
BuildArch: noarch
Requires: lib%name = %EVR

%description -n python3-module-%name
%summary.
%endif

%prep
%setup -a1 -a2
%autopatch -p1

%if_with python3
sed -i 's/"libbladeRF.so"/"libbladeRF.so.%sover"/' \
  host/libraries/libbladeRF_bindings/python/%name/_%name.py
%endif

%build
%cmake \
  -DTAGGED_RELEASE=ON \
  -DUDEV_RULES_PATH=%_udevrulesdir \
  -DBLADERF_GROUP=%bladerf_group \
%if 0%{?use_syslog}
  -DENABLE_LIBBLADERF_SYSLOG=ON \
%endif
  -DBUILD_DOCUMENTATION=ON
%cmake_build

%if_with python3
pushd host/libraries/libbladeRF_bindings/python
%pyproject_build
popd
%endif

%install
%cmake_install

install -d %buildroot%_sysusersdir
cat > %buildroot%_sysusersdir/%name.conf <<__EOF__
g	%bladerf_group	-
__EOF__

%if_with python3
pushd host/libraries/libbladeRF_bindings/python
%pyproject_install
popd
%endif

%files
%doc README.md COPYING CONTRIBUTORS CHANGELOG
%_bindir/bladeRF-*
%_libdir/libbladeRF.so.%sover
%_sysusersdir/%name.conf
%_udevrulesdir/*.rules
%_man1dir/*.1.*

%files -n lib%name-devel
%_libdir/libbladeRF.so
%_includedir/*.h
%_pkgconfigdir/libbladeRF.pc
%_datadir/cmake/bladeRF

%files -n lib%name-doc
%doc %_docdir/libbladeRF

%if_with python3
%files -n python3-module-%name
%_bindir/bladerf-tool
%python3_sitelibdir_noarch/%name
%python3_sitelibdir_noarch/%name-*.dist-info
%endif

%changelog
* Tue Dec 29 2026 Valery Zabrovsky <brow@altlinux.org> 1:2025.10-alt1
- New version 2025.10.
- Restore 'bladerf' group with sysusers file.
- Move libbladeRF docs to a separate package.
- Add package for Python bindings to libbladeRF.

* Thu Oct 31 2024 Anton Midyukov <antohami@altlinux.org> 1:2.5.0-alt3
- Fix build with gcc14

* Tue Aug 15 2023 Anton Midyukov <antohami@altlinux.org> 1:2.5.0-alt2
- allow access only to users in uucp group
- do not create group 'bladerf'

* Mon Jun 26 2023 Anton Midyukov <antohami@altlinux.org> 1:2.5.0-alt1
- New version 2.5.0.

* Mon Jun 28 2021 Anton Midyukov <antohami@altlinux.org> 2021.03-alt1
- new version 2021.03

* Thu Dec 10 2020 Anton Midyukov <antohami@altlinux.org> 2.2.1-alt1
- new version 2.2.1
- fix build with gcc10

* Mon Feb 04 2019 Anton Midyukov <antohami@altlinux.org> 2.2.0-alt1
- new version 2.2.0

* Mon Oct 30 2017 Anton Midyukov <antohami@altlinux.org> 1.8.0-alt2
- Merge packages libbladerf and bladerf-udev with bladerf.

* Wed Oct 18 2017 Anton Midyukov <antohami@altlinux.org> 1.8.0-alt1
- Initial build for ALT Sisyphus.
