%def_enable venus

Name: libvirglrenderer
Version: 1.3.0
Release: alt1.1

Summary: Virgl Rendering library
Group: System/Libraries
License: MIT

Url: https://gitlab.freedesktop.org/virgl/virglrenderer.git
Vcs: https://gitlab.freedesktop.org/virgl/virglrenderer.git
Source: %name-%version.tar

BuildRequires(pre): meson >= 0.55
BuildRequires: pkgconfig(libdrm) >= 2.4.50
BuildRequires: pkgconfig(libdrm_amdgpu) >= 2.4.121
BuildRequires: pkgconfig(gbm) >= 18.0.0
BuildRequires: pkgconfig(epoxy) >= 1.5.4
BuildRequires: pkgconfig(libva) pkgconfig(libva-drm)
BuildRequires: python3(yaml)
%{?_enable_venus:BuildRequires: pkgconfig(vulkan)}

%if_enabled venus
# the render server loads the Vulkan loader with dlopen()
Requires: libvulkan1
%endif

%description
The virgil3d rendering library is a library used by
qemu to implement 3D GPU support for the virtio GPU.

%package devel
Summary: Virgil3D renderer development files
Group: Development/C

Requires: %name = %version-%release

%description devel
Virgil3D renderer development files, used by
qemu to build against.

%package test-server
Summary: Virgil3D renderer testing server
Group: Emulators

Requires: %name = %version-%release
Requires: libEGL

%description test-server
Virgil3D renderer testing server is a server
that can be used along with the mesa virgl
driver to test virgl rendering without GL.

%prep
%setup

%build
%meson -Dvideo=true \
	%{subst_enable_meson_bool venus venus}
%meson_build

%install
%meson_install

%files
%doc COPYING
%_libdir/*.so.*
%if_enabled venus
%_libexecdir/virgl_render_server
%endif

%files devel
%_includedir/virgl
%_libdir/*.so
%_pkgconfigdir/*.pc

%files test-server
%_bindir/virgl_test_server

%changelog
* Tue Oct 20 2026 Vitaly Lipatov <lav@altlinux.ru> 1.3.0-alt1.1
- NMU: enable Venus (Vulkan paravirtualization) support (closes: #58643).
- test-server: require libEGL (dlopened via libepoxy)

* Thu Jul 23 2026 Alexey Shabalin <shaba@altlinux.org> 1.3.0-alt1
- updated from 1.1.1 to 1.3.0

* Mon May 19 2025 Alexey Shabalin <shaba@altlinux.org> 1.1.1-alt1
- New version 1.1.1.

* Tue Sep 24 2024 Alexey Shabalin <shaba@altlinux.org> 1.1.0-alt1
- New version 1.1.0.

* Fri Feb 09 2024 Alexey Shabalin <shaba@altlinux.org> 1.0.1-alt2
- Add info about CVE to changelog.

* Mon Jan 29 2024 Alexey Shabalin <shaba@altlinux.org> 1.0.1-alt1
- New version 1.0.1.

* Thu Nov 09 2023 Alexey Shabalin <shaba@altlinux.org> 1.0.0-alt1
- New version 1.0.0.

* Wed Jan 11 2023 Alexey Shabalin <shaba@altlinux.org> 0.10.4-alt1
- new version 0.10.4

* Mon Sep 26 2022 Alexey Shabalin <shaba@altlinux.org> 0.10.3-alt1
- new version 0.10.3 (Fixes: CVE-2022-0135)

* Thu Apr 22 2021 Alexey Shabalin <shaba@altlinux.org> 0.9.1-alt1
- new version 0.9.1

* Thu Feb 20 2020 Alexey Shabalin <shaba@altlinux.org> 0.8.2-alt1
- 0.8.2

* Fri Jan 24 2020 Alexey Shabalin <shaba@altlinux.org> 0.8.1.0.17.g845bc48-alt1
- upstream commit 845bc4889b2398921aee2fd62b883cddd1a1ac19

* Fri Oct 11 2019 Alexey Shabalin <shaba@altlinux.org> 0.8.0.0.34.4ac3a04c-alt1
- upstream commit 4ac3a04cb8a4b0d419bccbb7798b59aa098487a6

* Mon Oct 15 2018 Alexey Shabalin <shaba@altlinux.org> 0.7.0-alt1
- 0.7.0

* Fri Apr 28 2017 Alexey Shabalin <shaba@altlinux.ru> 0.6.0-alt1
- 0.6.0

* Thu May 19 2016 Alexey Shabalin <shaba@altlinux.ru> 0.5.0-alt1
- 0.5.0

* Thu Dec 17 2015 Alexey Shabalin <shaba@altlinux.ru> 0.3.0-alt0.1.git.e9d3c0c27
- initial build

