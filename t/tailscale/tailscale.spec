%global import_path github.com/tailscale/tailscale
%define _unpackaged_files_terminate_build 1
%define optflags_lto %nil

Name: tailscale
Version: 1.106.8
Release: alt1

Summary: A mesh VPN that makes it easy to connect your devices, wherever they are.
License: BSD-3-Clause
Group: System/Servers

Url: https://tailscale.com/
Vcs: https://github.com/tailscale/tailscale.git
Source0: %name-%version.tar
Source1: %name-vendor.tar

ExclusiveArch:  %go_arches
BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang golang
BuildRequires: /proc

%description
Tailscale is a mesh VPN (Virtual Private Network) service that streamlines
connecting devices and services securely across different networks. It enables
encrypted point-to-point connections using the open source WireGuard protocol,
which means only devices on your private network can communicate with each other.

Unlike traditional VPNs, which tunnel all network traffic through a central
gateway server, Tailscale creates a peer-to-peer mesh network
(known as a tailnet). However, you can still use Tailscale like
a traditional VPN by routing all traffic through an exit node.

%prep
%setup -a1
sed -i 's|/etc/default/tailscaled|/etc/sysconfig/tailscaled|' ./cmd/tailscaled/tailscaled.service

%build
export BUILDDIR="$PWD/.gopath"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export TAGS="netgo,builtinassets"

# See build_dist.sh
export LDFLAGS="-X tailscale.com/version.shortStamp=%version \
         -X tailscale.com/version.longStamp=%version-%release"

%golang_prepare
%golang_build ./cmd/tailscale
%golang_build ./cmd/tailscaled

%install
export BUILDDIR="$PWD/.gopath"
export IGNORE_SOURCES=1
%golang_install
mkdir %buildroot%_sbindir
mv -vf -- %buildroot%_bindir/tailscaled %buildroot%_sbindir/tailscaled

install -Dm644 cmd/tailscaled/tailscaled.service %buildroot%_unitdir/tailscaled.service
install -Dm644 cmd/tailscaled/tailscaled.defaults %buildroot%_sysconfdir/sysconfig/tailscaled

%post
%systemd_post tailscaled.service

%preun
%systemd_preun tailscaled.service

%files
%_bindir/tailscale
%_sbindir/tailscaled
%_unitdir/tailscaled.service
%_sysconfdir/sysconfig/tailscaled
%doc README.md LICENSE PATENTS

%changelog
* Mon Dec 28 2026 Egor Ignatov <egori@altlinux.org> 1.106.8-alt1
- New version 1.106.8.

* Tue Dec 22 2026 Egor Ignatov <egori@altlinux.org> 1.106.7-alt1
- New version 1.106.7.

* Tue Dec 15 2026 Egor Ignatov <egori@altlinux.org> 1.106.6-alt1
- New version 1.106.6.

* Mon Dec 14 2026 Egor Ignatov <egori@altlinux.org> 1.106.5-alt1
- New version 1.106.5.

* Fri Dec 04 2026 Egor Ignatov <egori@altlinux.org> 1.106.4-alt1
- New version 1.106.4.

* Wed Dec 02 2026 Egor Ignatov <egori@altlinux.org> 1.106.3-alt1
- New version 1.106.3.

* Wed Nov 25 2026 Egor Ignatov <egori@altlinux.org> 1.106.1-alt1
- New version 1.106.1.

* Tue Nov 24 2026 Egor Ignatov <egori@altlinux.org> 1.106.0-alt1
- New version 1.106.0.

* Sun Nov 15 2026 Egor Ignatov <egori@altlinux.org> 1.104.7-alt1
- New version 1.104.7.

* Wed Nov 11 2026 Egor Ignatov <egori@altlinux.org> 1.104.6-alt1
- New version 1.104.6.

* Tue Nov 03 2026 Egor Ignatov <egori@altlinux.org> 1.104.5-alt1
- New version 1.104.5.

* Wed Oct 28 2026 Egor Ignatov <egori@altlinux.org> 1.104.4-alt1
- New version 1.104.4.

* Fri Oct 23 2026 Egor Ignatov <egori@altlinux.org> 1.104.2-alt1
- New version 1.104.2.

* Thu Oct 08 2026 Egor Ignatov <egori@altlinux.org> 1.104.1-alt1
- New version 1.104.1.

* Tue Oct 06 2026 Egor Ignatov <egori@altlinux.org> 1.104.0-alt1
- New version 1.104.0.

* Tue Sep 29 2026 Egor Ignatov <egori@altlinux.org> 1.102.5-alt1
- New version 1.102.5.

* Thu May 08 2025 Semen Fomchenkov <armatik@altlinux.org> 1.82.5-alt2
- spec: fix Vcs URL

* Thu May 01 2025 Semen Fomchenkov <armatik@altlinux.org> 1.82.5-alt1
- Initial build for Sisyphus.
