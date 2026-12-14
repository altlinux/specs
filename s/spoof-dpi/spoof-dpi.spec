%def_disable snapshot

%define _name SpoofDPI
# binary renamed in 0.11.0
%define binary_name spoofdpi
%define old_binary_name spoof-dpi
%define ver_major 1.8
%define import_path github.com/xvzc/%_name

%def_disable bootstrap

Name: %old_binary_name
Version: %ver_major.2
Release: alt1

Summary: A simple and fast software designed to bypass Deep Packet Inspection
License: Apache-2.0
Group: Networking/Other
Url: https://github.com/xvzc/SpoofDPI

Vcs: https://github.com/xvzc/SpoofDPI.git

%if_disabled snapshot
Source: %url/archive/v%version/%_name-%version.tar.gz
%else
Source: %_name-%version.tar
%endif
%{?_disable_bootstrap:Source1: %_name-%version-vendor.tar}

ExcludeArch: %ix86

BuildRequires(pre): rpm-build-golang
BuildRequires: golang libpcap-devel

%description
%{summary}.

%prep
%setup -n %binary_name-%version %{?_disable_bootstrap: -a1}
%{?_enable_bootstrap:go mod vendor
tar -cf %_sourcedir/%_name-%version-vendor.tar vendor/}

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export GOFLAGS="${GOFLAGS-} -buildvcs=false"
export VERSION=%version

%golang_prepare

cd .build/src/%import_path
%golang_build cmd/%binary_name

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1

%golang_install

%files
%_bindir/%binary_name
%doc *.md

%changelog
* Mon Dec 14 2026 Yuri N. Sedunov <aris@altlinux.org> 1.8.2-alt1
- 1.8.2

* Thu Dec 03 2026 Yuri N. Sedunov <aris@altlinux.org> 1.6.1-alt1
- 1.6.1

* Thu Nov 19 2026 Yuri N. Sedunov <aris@altlinux.org> 1.6.0-alt1
- 1.6.0

* Sun Oct 18 2026 Yuri N. Sedunov <aris@altlinux.org> 1.5.5-alt1
- 1.5.5

* Wed Sep 30 2026 Yuri N. Sedunov <aris@altlinux.org> 1.5.4-alt1
- 1.5.4

* Mon May 18 2026 Yuri N. Sedunov <aris@altlinux.org> 1.5.3-alt1
- 1.5.3

* Thu May 14 2026 Yuri N. Sedunov <aris@altlinux.org> 1.5.2-alt1
- 1.5.2

* Wed May 06 2026 Yuri N. Sedunov <aris@altlinux.org> 1.5.1-alt1
- 1.5.1

* Tue May 05 2026 Yuri N. Sedunov <aris@altlinux.org> 1.5.0-alt1
- 1.5.0

* Sun May 03 2026 Yuri N. Sedunov <aris@altlinux.org> 1.4.1-alt1
- 1.4.1

* Thu Apr 30 2026 Yuri N. Sedunov <aris@altlinux.org> 1.4.0-alt1
- 1.4.0

* Mon Apr 06 2026 Yuri N. Sedunov <aris@altlinux.org> 1.3.1-alt1
- 1.3.1

* Mon Dec 22 2025 Yuri N. Sedunov <aris@altlinux.org> 1.2.1-alt1
- 1.2.1

* Tue Dec 16 2025 Yuri N. Sedunov <aris@altlinux.org> 1.2.0-alt1
- 1.2.0

* Mon Nov 24 2025 Yuri N. Sedunov <aris@altlinux.org> 1.1.3-alt1
- 1.1.3

* Sat Nov 08 2025 Yuri N. Sedunov <aris@altlinux.org> 1.0.1-alt1
- 1.0.1

* Thu Nov 06 2025 Yuri N. Sedunov <aris@altlinux.org> 0.12.2-alt1
- 0.12.2

* Fri Sep 20 2024 Yuri N. Sedunov <aris@altlinux.org> 0.12.0-alt1
- updated to v0.12.0-1-ga2993ac

* Fri Aug 30 2024 Yuri N. Sedunov <aris@altlinux.org> 0.11.1-alt1
- updated to v0.11.1-11-g7d6bc4c

* Wed Aug 28 2024 Yuri N. Sedunov <aris@altlinux.org> 0.11.0-alt1
- 0.11.0

* Sun Aug 25 2024 Yuri N. Sedunov <aris@altlinux.org> 0.10.11-alt1
- 0.10.11

* Thu Aug 22 2024 Yuri N. Sedunov <aris@altlinux.org> 0.10.10-alt1
- updated to v0.10.10-2-gd97d4e4

* Fri Aug 16 2024 Yuri N. Sedunov <aris@altlinux.org> 0.10.8-alt1
- 0.10.8

* Tue Aug 06 2024 Yuri N. Sedunov <aris@altlinux.org> 0.10.6-alt1
- first build for Sisyphus



