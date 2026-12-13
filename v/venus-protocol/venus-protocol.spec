%define _unpackaged_files_terminate_build 1

Name: venus-protocol
Summary: Venus is a Virtio-GPU protocol for Vulkan command serialization
Version: 1.1.3
Release: alt1
Group: Development/C
License: MIT

Url: https://docs.mesa3d.org/drivers/venus.html
Vcs: https://gitlab.freedesktop.org/virgl/venus-protocol

Source: %name-%version.tar

BuildRequires(pre): meson
BuildRequires: python3-module-mako libvulkan-devel

BuildArch: noarch

%description
Venus is a Virtio-GPU protocol for Vulkan command serialization.

%package devel
Summary: %name development headers
Group: Development/C

%description devel
%name development headers

%prep
%setup

%build
%meson --libdir=%_datadir
%meson_build

%install
%meson_install

%files devel
%_includedir/%name
%_datadir/pkgconfig/*.pc

%changelog
* Wed Dec 02 2026 L.A. Kostis <lakostis@altlinux.ru> 1.1.3-alt1
- Initial build for ALTLinux.
