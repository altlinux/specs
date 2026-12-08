%define build_type RelWithDebInfo
%define _cmake %cmake -DCMAKE_BUILD_TYPE=%build_type
%define _unpackaged_files_terminate_build 1
%define git %nil

%def_enable tests

Name: nvtop
Version: 3.4.0
Release: alt1

Summary: (h)top like task monitor for AMD, Intel and Nvidia GPUs
Group: Monitoring
License: GPLv3
Url: https://github.com/Syllo/nvtop
Vcs: https://github.com/Syllo/nvtop

Packager: L.A. Kostis <lakostis@altlinux.org>

Source: %name-%version.tar
Patch0: %name-%version-%release.patch
Patch1: %name-%version-alt-disable-tests.patch

BuildRequires(pre): cmake
BuildRequires: gcc-c++ libsystemd-devel libudev-devel libdrm-devel libncurses-devel
# qualcomm NPU performance monitoring
%ifarch aarch64
BuildRequires: libqcnpuperf-devel
%endif
%if_enabled tests
BuildRequires: libgtest-devel ctest
%endif

%description
NVTOP stands for Neat Videocard TOP, a (h)top like task monitor for GPUs and
accelerators. It can handle multiple GPUs and print information about them in a
htop-familiar way.

Currently supported vendors are AMD (Linux amdgpu driver), Apple (limited M1 &
M2 support), Huawei (Ascend), Intel (Linux i915/Xe drivers), NVIDIA (Linux
proprietary divers), Qualcomm Adreno (Linux MSM driver), Broadcom VideoCore
(Linux v3d driver), Rockchip, MetaX (MXSML driver), Enflame (Linux EFML
driver), Tenstorrent (Linux tt-kmd driver).  Rockchip, MetaX (MXSML driver),
Enflame (Linux EFML driver), Iluvatar CoreX (ixML / libixml).

%prep
%setup
%autopatch -p1

%build
%_cmake \
	-DNVIDIA_SUPPORT=ON \
	-DAMDGPU_SUPPORT=ON \
%ifarch x86_64 %ix86
	-DRADEON_SUPPORT=ON \
%endif
%if_enabled tests
	-DBUILD_TESTING=ON \
%endif
	-DINTEL_SUPPORT=ON
%cmake_build

%install
%cmake_install

%if_enabled tests
%check
pushd %_cmake__builddir
make test
popd
%endif

%files
%doc README.* COPYING
%_bindir/%name
%_man1dir/%name.*
%_iconsdir/hicolor/scalable/apps/%name.svg
%_desktopdir/%name.desktop
%_datadir/metainfo/io.github.syllo.%name.metainfo.xml

%changelog
* Mon Dec 07 2026 L.A. Kostis <lakostis@altlinux.ru> 3.4.0-alt1
- 3.4.0.
- Enable legacy radeon support.
- Disable nvidia uma tests.
- BR: added libqcnpuperf-devel (QCOM NPU support).

* Mon May 11 2026 L.A. Kostis <lakostis@altlinux.ru> 3.3.2-alt3
- Drop libnvidia-ml requirement (closes #59079).

* Tue Mar 03 2026 L.A. Kostis <lakostis@altlinux.ru> 3.3.2-alt2
- Enable debuginfo.
- Enable tests.

* Mon Mar 02 2026 L.A. Kostis <lakostis@altlinux.ru> 3.3.2-alt1
- 3.3.2.

* Mon Jan 19 2026 L.A. Kostis <lakostis@altlinux.ru> 3.3.1-alt1
- 3.3.1.

* Sat Apr 19 2025 L.A. Kostis <lakostis@altlinux.ru> 3.2.0-alt1
- 3.2.0.

* Tue Mar 05 2024 L.A. Kostis <lakostis@altlinux.ru> 3.1.0-alt1
- 3.1.0.

* Thu Jun 15 2023 L.A. Kostis <lakostis@altlinux.ru> 3.0.2-alt1
- 3.0.2.

* Wed May 24 2023 L.A. Kostis <lakostis@altlinux.ru> 3.0.1-alt3.g04721e3
- Updated to GIT 04721e3:
  + MSM/Adreno support
  + fix AMD gpu tx/rx readings.

* Thu May 04 2023 L.A. Kostis <lakostis@altlinux.ru> 3.0.1-alt2
- Fix requires for nvidia.

* Wed May 03 2023 L.A. Kostis <lakostis@altlinux.ru> 3.0.1-alt1
- Initial build for ALTLinux.
