%define _unpackaged_files_terminate_build 1

%global import_path github.com/juanfont/headscale

Name: headscale
Version: 0.29.9
Release: alt1

Summary: An open source, self-hosted implementation of the Tailscale control server
License: BSD-3-Clause
Group: System/Servers
Url: https://headscale.net/stable
Vcs: https://github.com/juanfont/headscale

Source0: %name-%version.tar
Source1: vendor.tar
Patch0: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang golang >= 1.26.5

%description
Tailscale is a modern VPN built on top of Wireguard.
It works like an overlay network between the computers of your
networks - using NAT traversal.

Everything in Tailscale is Open Source, except the GUI clients for
proprietary OS (Windows and macOS/iOS), and the control server.

The control server works as an exchange point of Wireguard public keys for
the nodes in the Tailscale network. It assigns the IP addresses of
the clients, creates the boundaries between each user, enables sharing
machines between users, and exposes the advertised routes of your nodes.

A Tailscale network (tailnet) is private network which Tailscale assigns
to a user in terms of private users or an organisation.

%prep
%setup -a 1
%patch0 -p1

# disable autoupdate
sed -i 's/^disable_check_updates: false$/disable_check_updates: true/' \
    config-example.yaml
grep -qx 'disable_check_updates: true' config-example.yaml

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"

export LDFLAGS="-X %import_path/hscontrol/types.version=v%version"
export CGO_ENABLED=0

%golang_prepare

cd .build/src/%import_path
%golang_build ./cmd/headscale

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1

%golang_install

install -pDm 0644 packaging/systemd/headscale.service %buildroot%_unitdir/headscale.service
install -pDm 0644 config-example.yaml %buildroot%_sysconfdir/headscale/config.yaml

install -d %buildroot%_localstatedir/headscale

%pre
groupadd --system --force headscale > /dev/null 2>&1 ||:
useradd --system \
  --gid headscale \
  --no-create-home \
  --home-dir %_localstatedir/headscale \
  --shell /sbin/nologin \
  --comment 'Headscale default user' \
  headscale > /dev/null 2>&1 ||:

%post
%post_systemd headscale.service

%preun
%preun_systemd headscale.service

%files
%doc LICENSE README.md CHANGELOG.md
%_bindir/headscale
%_unitdir/headscale.service
%dir %_sysconfdir/headscale
%attr(640, root, headscale) %config(noreplace) %_sysconfdir/headscale/config.yaml
%attr(750, headscale, headscale) %dir %_localstatedir/headscale

%changelog
* Tue Dec 22 2026 Egor Ignatov <egori@altlinux.org> 0.29.9-alt1
- New version 0.29.9.

* Fri Nov 27 2026 Egor Ignatov <egori@altlinux.org> 0.29.8-alt1
- New version 0.29.8.

* Mon Nov 02 2026 Egor Ignatov <egori@altlinux.org> 0.29.7-alt1
- New version 0.29.7.

* Mon Oct 26 2026 Egor Ignatov <egori@altlinux.org> 0.29.6-alt1
- New version 0.29.6.

* Wed Oct 14 2026 Egor Ignatov <egori@altlinux.org> 0.29.5-alt1
- New version 0.29.5.

* Tue Sep 29 2026 Egor Ignatov <egori@altlinux.org> 0.29.4-alt1
- New version 0.29.4.

* Sun Mar 01 2026 Alexander Stepchenko <geochip@altlinux.org> 0.28.0-alt1
- Initial build.
